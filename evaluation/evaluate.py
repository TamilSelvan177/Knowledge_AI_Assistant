import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from chatbot.rag import ask_question

TEST_FILE = PROJECT_ROOT / "evaluation" / "questions.json"


def main():
    tests = json.loads(TEST_FILE.read_text(encoding="utf-8"))

    total = len(tests)

    print("=" * 70)
    print("             RAG CHATBOT EVALUATION")
    print("=" * 70)
    print(f"Total test questions: {total}")

    for number, test in enumerate(tests, start=1):

        result = ask_question(test["question"])

        print("\n" + "=" * 70)
        print(f"TEST {number}/{total}")
        print("=" * 70)

        print("\nQuestion:")
        print(test["question"])

        print("\nExpected Answer:")
        print(test["expected_answer"])

        print("\nGenerated Answer:")
        print(result["answer"])

        print("\nRetrieved Sources:")
        for source in result.get("sources", []):
            print(source)

        print("\nHuman Evaluation:")
        try:
            review = input(
                "Enter Correct / Partially Correct / Incorrect: "
            )
        except EOFError:
            review = "Not evaluated (non-interactive)"

        print(f"Your Review: {review}")

    print("\n" + "=" * 70)
    print("           EVALUATION COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()
