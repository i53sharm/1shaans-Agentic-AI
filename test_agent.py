"""Test the Facility Agent."""

import sys
sys.path.append('src')

from agents.facility_agent import FacilityAgent

print("=" * 70)
print("TESTING FACILITY AGENT")
print("=" * 70)

# Initialize agent
agent = FacilityAgent()

# Test questions
questions = [
    "Which buildings have underutilized space?"
]

for i, question in enumerate(questions, 1):
    print(f"\n{'='*70}")
    print(f"TEST {i}: {question}")
    print('='*70)
    
    result = agent.process_query(question)
    
    print(f"\n📊 RESPONSE:")
    print(result.response)
    print(f"\n🔧 Tools used: {[t.tool for t in result.tool_executions]}")
    print(f"⏱️  Elapsed: {result.metadata.get('elapsed_ms', 0)}ms")
    print()

print("\n" + "=" * 70)
print("✅ AGENT TESTS COMPLETE!")
print("=" * 70)
