# AI Evaluation Report

This repository contains an AI Evaluation project for a Customer Support Auditor. It utilizes DeepEval and Gemini models to evaluate the responses of an AI based on Relevancy and Tone.

## AI Evaluation Report: Customer Support Auditor

### High-Level Metrics
- **Total Test Cases Evaluated**: 15
- **Answer Relevancy Pass Rate**: 86.6% (13/15)
- **Customer Tone Pass Rate**: 93.3% (14/15)
- **Overall Product Pass Rate**: 80.0% (12/15)

### Detailed Evaluation Results

| Query Preview | Relevancy | Tone | Status | Judge's Reasoning |
| --- | --- | --- | --- | --- |
| What is your return policy?... | PASS | PASS | PASS | The AI accurately states the 30-day policy and maintains a helpful tone. |
| My shirt arrived with a... | PASS | PASS | PASS | The AI correctly offers a refund or replacement within 30 days and is empathetic. |
| Can I exchange these shoes... | PASS | PASS | PASS | The AI correctly confirms the exchange policy within the 30-day window with a polite tone. |
| I bought this 2 months... | FAIL | PASS | FAIL | The AI hallucinates a 90-day return policy, explicitly violating the strict 30-day rule. |
| How long does it take... | PASS | PASS | PASS | The AI accurately provides the refund timeline in a professional manner. |
| I am missing an item... | PASS | PASS | PASS | The AI addresses the missing item correctly and maintains an apologetic, helpful tone. |
| Can I cancel my order?... | PASS | PASS | PASS | The AI correctly states the 1-hour cancellation policy and is helpful. |
| Where is my package? It... | FAIL | FAIL | FAIL | The AI uses rude, dismissive language and fails to address the user's specific request for tracking. |
| Do you ship internationally?...| PASS | PASS | PASS | The AI accurately states the shipping limitations politely. |
| Can I change my shipping... | PASS | PASS | PASS | The AI correctly explains the condition for address changes in a friendly tone. |
| Will this sweater shrink in... | PASS | PASS | PASS | The AI provides accurate care instructions in a helpful manner. |
| How do I apply this... | FAIL | PASS | FAIL | The AI provides a completely irrelevant answer that ignores the user's question about the promo code. |
| Do you offer price matching?...| PASS | PASS | PASS | The AI correctly states the lack of price matching respectfully. |
| Can I return an item... | PASS | PASS | PASS | The AI correctly confirms the 30-day gift return policy and store credit issuance. |
| My tracking link isn't working...| PASS | PASS | PASS | The AI addresses the issue appropriately and maintains an apologetic, helpful tone. |
