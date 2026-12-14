import argparse
import json


def build_prompt(
    task: str,
    role: str = "Senior Domain Specialist",
    audience: str = "Practitioner",
    tone: str = "Clear, structured, and actionable",
    output_format: str = "Markdown with bullet points and examples",
    constraints: list[str] | None = None,
    examples: list[tuple[str, str]] | None = None,
) -> str:
    constraints = constraints or [
        "Do not invent facts, URLs, metrics, or APIs.",
        "State assumptions explicitly when requirements are underspecified.",
    ]
    examples = examples or []

    sections = [
        f"# ROLE\nAct as a {role} communicating with a {audience}.",
        f"# OBJECTIVE\n{task.strip()}",
        f"# TONE & STYLE\n{tone}",
        f"# OUTPUT FORMAT\n{output_format}",
        "# CONSTRAINTS\n" + "\n".join(f"- {c}" for c in constraints),
    ]

    if examples:
        ex_blocks = []
        for idx, (inp, out) in enumerate(examples, start=1):
            ex_blocks.append(f"Example {idx} Input:\n{inp}\nExample {idx} Output:\n{out}")
        sections.append("# FEW-SHOT EXAMPLES\n" + "\n\n".join(ex_blocks))

    sections.append("# EXECUTION\nFollow every section above strictly before producing the final answer.")
    return "\n\n".join(sections)


def main() -> None:
    parser = argparse.ArgumentParser(description="Structured Prompt Builder")
    parser.add_argument("--task", required=True, help="Core task or goal")
    parser.add_argument("--role", default="Technical Architect", help="Persona role")
    parser.add_argument("--audience", default="Software Developer", help="Target audience")
    parser.add_argument("--format", dest="output_format", default="Markdown checklist", help="Desired output format")
    parser.add_argument("--constraint", action="append", dest="constraints", help="Add a constraint rule")
    parser.add_argument("--json", action="store_true", help="Output as JSON payload")
    args = parser.parse_args()

    prompt_text = build_prompt(
        task=args.task,
        role=args.role,
        audience=args.audience,
        output_format=args.output_format,
        constraints=args.constraints,
    )

    if args.json:
        print(json.dumps({"role": args.role, "prompt": prompt_text}, indent=2))
    else:
        print(prompt_text)


if __name__ == "__main__":
    main()
