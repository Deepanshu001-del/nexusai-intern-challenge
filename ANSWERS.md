
# Task 5 Answers

## 1. Partial Speech Transcripts
It is generally better to query the database early using partial transcripts. Early querying allows the system to retrieve possible customer history, past tickets, and relevant knowledge base articles while the customer is still speaking. This reduces latency and improves response time. Waiting for the complete transcript may increase accuracy slightly but can introduce delays that negatively affect the real-time experience. Therefore, a hybrid approach is ideal: start early queries based on partial intent detection and refine results once the full transcript is available.

## 2. CSAT-based Knowledge Base
If certain knowledge base articles consistently produce low CSAT scores, they should be flagged for review. An automated monitoring system can track article usage and associated customer satisfaction ratings. Articles with poor scores may contain outdated instructions, confusing explanations, or missing steps. By identifying these patterns, the team can revise or replace the problematic content.

## 3. Angry Customer Scenario
When a customer says they have called five times and nothing works, the AI should acknowledge frustration and escalate quickly. The response should be empathetic and action-oriented. Example: “I’m really sorry for the repeated trouble you’ve experienced. Let me escalate this to a human specialist immediately so we can resolve it as quickly as possible.”

## 4. Feature to Improve System
A proactive issue prediction feature could significantly improve the system. By analyzing historical ticket data, network logs, and billing issues, the AI could anticipate problems before customers report them. This predictive approach would allow telecom providers to notify customers early and prevent frustration.
