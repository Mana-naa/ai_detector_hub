import asyncio
from rich.console import Console
from rich.table import Table
from aggregator import DetectorAggregator
from detectors.heuristics import StylometryDetector


async def main():
    console = Console()
    console.print("[bold cyan]=== AI Meta-Detector Hub ===[/bold cyan]\n")

    text = console.input("[bold yellow]Paste the text to analyze:[/bold yellow]\n> ")

    detectors = [
        StylometryDetector(),
        # Add more detectors here (APIs or local models)
    ]

    aggregator = DetectorAggregator(detectors)
    report = await aggregator.run_all(text)

    table = Table(title="Detection Breakdown")
    table.add_column("Detector", style="cyan")
    table.add_column("AI Probability", justify="right", style="magenta")
    table.add_column("Confidence", style="green")
    table.add_column("Details", style="white")

    for res in report["results"]:
        table.add_row(
            res.detector_name,
            f"{res.ai_probability}%",
            res.confidence,
            res.details
        )

    verdict = report["verdict"]
    avg_score = report["average_ai_probability"]

    console.print("\n", table)
    console.print(
        f"\n[bold]Final Verdict:[/bold] {verdict} "
        f"([bold magenta]{avg_score}%[/bold magenta])\n"
    )


if __name__ == "__main__":
    asyncio.run(main())
