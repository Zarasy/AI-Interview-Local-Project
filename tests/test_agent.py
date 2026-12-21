import unittest
from unittest.mock import patch
from agent import LocalInterview, load_instructions, start_intent, finish_intent
from model import KNOWLEDGE, QUESTIONS, InterviewError, OpenAIResponses

class Model:
    def __init__(self):
        self.calls=[]
        self.fail=False
    def __call__(self,name,schema,instructions,data):
        self.calls.append((name,instructions,data))
        if self.fail: raise InterviewError("Mock API failure")
        if name=="interview_question":
            return {"question":data["seed"]["prompt"]}
        return {"concept_scores":[2,1,2],"application":2,"clarity":1,"strengths":["Mock strength"],
                "gaps":["Mock gap"],"errors":[],"improved_answer":"Mock model answer","review_reason":"Mock review"}

class Tests(unittest.TestCase):
    def setUp(self):
        self.now=0
        self.model=Model()
        self.engine=LocalInterview(self.model,clock=lambda:self.now,chooser=lambda pool:pool[0])
    def test_instruction_and_data(self):
        info=load_instructions()
        self.assertIn("AGENTS.md",info)
        self.assertIn("SKILL.md",info)
        self.assertEqual(len(KNOWLEDGE),26)
        self.assertEqual(len(QUESTIONS),52)
        self.assertTrue(all(source in KNOWLEDGE for q in QUESTIONS for source in q["source_ids"]))
        for text in ["Start interview","Start an interview","Can we begin the interview?","Begynd interview"]:
            self.assertTrue(start_intent(text))
        self.assertFalse(start_intent("Do not start interview"))
        self.assertTrue(finish_intent("finish interview"))
        self.assertFalse(finish_intent("I think a business should finish a project"))
    def test_four_questions_without_early_feedback(self):
        q=self.engine.start()
        self.assertEqual(q["difficulty"],"basic")
        for i in range(4):
            self.engine.submit("This is an actual mocked response "+str(i+1))
            if i<3:
                with self.assertRaises(InterviewError): self.engine.evaluate()
                self.engine.next_question()
        self.assertEqual([q["difficulty"] for q in self.engine.questions],["basic","intermediate","intermediate","advanced"])
        self.assertEqual(len(set(q["id"] for q in self.engine.questions)),4)
        self.assertEqual(len(self.model.calls),4)
        self.engine.evaluate()
        self.assertEqual(self.engine.state,"complete")
        self.assertIn("32/40 (80%)",self.engine.feedback_text())
        self.assertIn("actual mocked response 4",self.engine.transcript())
        self.assertEqual(len(self.model.calls),8)
        self.assertTrue(all("AGENTS.md" in c[1] and "SKILL.md" in c[1] for c in self.model.calls))
    def test_cutoff_and_skip(self):
        self.engine.start()
        self.now=160
        self.engine.submit("skip")
        self.engine.next_question()
        self.now=246
        self.assertEqual(self.engine.submit("Example second answer"),"evaluating")
        self.engine.evaluate()
        self.assertEqual(len(self.engine.questions),2)
        self.assertIn("8/20",self.engine.feedback_text())
        self.assertIn("SHORTENED INTERVIEW",self.engine.transcript())
        self.assertEqual(self.engine.elapsed,246)
    def test_explicit_finish(self):
        self.engine.start()
        self.engine.submit("One answer")
        self.engine.next_question()
        self.engine.finish()
        self.engine.evaluate()
        self.assertIn("8/10",self.engine.feedback_text())
        self.assertIn("[Not answered]",self.engine.transcript())
    def test_zero_answers(self):
        self.engine.start()
        self.engine.finish()
        self.assertEqual(self.engine.state,"incomplete")
        self.assertIn("No score",self.engine.transcript())
        self.assertNotIn("Practice score:",self.engine.transcript())
    def test_retry_no_duplicate_answer(self):
        self.engine.start()
        self.engine.submit("First answer")
        self.model.fail=True
        with self.assertRaises(InterviewError): self.engine.next_question()
        self.assertEqual(len(self.engine.answers),1)
        self.assertEqual(len(self.engine.questions),1)
        self.model.fail=False
        self.engine.next_question()
        self.engine.submit("Second")
        self.engine.finish()
        self.model.fail=True
        with self.assertRaises(InterviewError): self.engine.evaluate()
        self.assertEqual(self.engine.state,"evaluating")
        self.model.fail=False
        self.engine.evaluate()
        self.assertEqual(self.engine.state,"complete")
    @patch("model.urlopen")
    def test_api_shape(self,urlopen):
        import json
        resp=urlopen.return_value.__enter__.return_value
        resp.read.return_value=json.dumps({"status":"completed","output":[{"content":[{"type":"output_text","text":"{\"question\":\"Mock question?\"}"}]}]}).encode()
        out=OpenAIResponses("mock-key","gpt-4.1-mini")("test",{"type":"object"},"instructions",{"data":"x"})
        self.assertEqual(out["question"],"Mock question?")
        req=urlopen.call_args.args[0]
        self.assertEqual(req.full_url,"https://api.openai.com/v1/responses")
        self.assertFalse(json.loads(req.data)["store"])

if __name__=="__main__":
    unittest.main()
