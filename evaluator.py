import os
import csv
from deepeval import evaluate
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import AnswerRelevancyMetric, GEval
from deepeval.models import GeminiModel
import time
import asyncio

class ThrottledGeminiModel(GeminiModel):
    def generate(self, *args, **kwargs):
        time.sleep(13)
        return super().generate(*args, **kwargs)
        
    async def a_generate(self, *args, **kwargs):
        await asyncio.sleep(13)
        return await super().a_generate(*args, **kwargs)

# 1. Paste your Google AI Studio API Key here
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY", "YOUR_API_KEY_HERE")

# 2. Initialize the Gemini Model to act as our Judge
gemini_judge_1 = ThrottledGeminiModel(model="gemini-flash-latest")
gemini_judge_2 = ThrottledGeminiModel(model="gemini-flash-lite-latest")

# 3. Define the Business Metrics using the Gemini Judge
relevancy_metric = AnswerRelevancyMetric(
    threshold=0.7, 
    model=gemini_judge_1,
    async_mode=False
)

tone_metric = GEval(
    name="Customer Support Tone",
    criteria="Determine if the actual output is polite, professional, and helpful. Penalize any rude, toxic, aggressive, or dismissive language.",
    evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
    threshold=0.8,
    model=gemini_judge_2,
    async_mode=False
)

# 4. Load the Golden Dataset from the CSV
test_cases = []
with open('dataset.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        test_case = LLMTestCase(
            input=row['user_query'],
            expected_output=row['expected_answer'],
            actual_output=row['actual_ai_response']
        )
        test_cases.append(test_case)

# 5. Run the Evaluation Pipeline
from deepeval.evaluate.configs import AsyncConfig
print("Starting the evaluation pipeline... Gemini is now grading the responses (throttled).")
evaluate(test_cases, [relevancy_metric, tone_metric], async_config=AsyncConfig(run_async=False))