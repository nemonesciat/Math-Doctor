import unittest
from chat_adapter import normalize
from score_chat import answer, transitions
from conversation import execute

class TestConversation(unittest.TestCase):
    def test_format(self):
        s='**CALL** `math_rank`\n```json\n{"matrix":[[1]]}\n```\n**Reason:** check'
        self.assertEqual(normalize(s),'CALL math_rank {"matrix": [[1]]}')
        self.assertIsNone(normalize(s+" CALL math_rank {}"))
        self.assertIsNone(normalize('CALL math_rank {"matrix":[],"matrix":[[2]]}'))
        self.assertIsNone(normalize('CALL other {}'))
        self.assertIsNone(normalize('Reason first. '+s))
        self.assertIsNone(normalize('CALL math_rank {} {}'))
        self.assertIsNone(normalize('CALL math_rank {"matrix":'))
        self.assertEqual(execute(None,"CALL other {}")["status"],"invalid")
        self.assertEqual(execute(None,"No tool needed")["status"],"skip")

    def test_numbers(self):
        self.assertEqual(answer({"text":"**ANSWER: -11**"}),-11)
        self.assertEqual(answer({"text":"ANSWER: 1. Because"}),1)
        self.assertIsNone(answer({"text":"ANSWER: 1.5"}))
        self.assertIsNone(answer({"text":"ANSWER: 9/2"}))
        self.assertIsNone(answer({"text":"guessing 11"}))

    def test_preservation(self):
        self.assertEqual(transitions([True,True,False,False],[True,False,True,False]),
                         dict(retained=1,losses=1,gains=1,neither=1))
