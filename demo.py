
"""
Healthcare SLM Assistant - Offline CLI Demo
Local Qwen2.5-0.5B-Instruct
Clinician verification is mandatory.
"""

from app import analyze_text


def main():
    print("=" * 55)
    print("       HEALTHCARE SLM ASSISTANT")
    print("       Local Qwen2.5-0.5B Model")
    print("       Clinician review is mandatory")
    print("=" * 55)

    while True:
        text = input("\nEnter medical text (or type exit): ").strip()

        if text.lower() == "exit":
            print("Demo closed.")
            break

        if not text:
            print("Please enter some text.")
            continue

        try:
            result = analyze_text(text)

            print("\nSIMPLE ENGLISH:")
            print(result["simple_english"])

            print("\nHINDI EXPLANATION:")
            print(result["simple_hindi"])

            print("\nNEEDS CLINICIAN REVIEW:")
            print(result["needs_review"])

            if result["review_reasons"]:
                print("\nREVIEW REASONS:")
                for reason in result["review_reasons"]:
                    print("-", reason)

            print("\nIMPORTANT: Verify all outputs with a qualified clinician.")

        except Exception as error:
            print("\nError:", error)


if __name__ == "__main__":
    main()
