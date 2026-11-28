from graph.workflow import run_workflow


print("=" * 50)
print("       MULTI-AGENT AI WORKFLOW")
print("=" * 50)

question = input("\nEnter your research question: ")

result = run_workflow(question)

print("\n" + "=" * 50)
print("             FINAL RESULT")
print("=" * 50)

print("\nQUESTION:")
print(result["question"])

print("\nFINAL REPORT:")
print(result["final_report"])

print("\nREVIEW FEEDBACK:")
print(result["feedback"])

print("\nAPPROVED:")
print(result["approved"])

print("\nWorkflow completed successfully!")