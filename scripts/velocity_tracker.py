#!/usr/bin/env python3
"""
Velocity Tracker

Reads sprint velocity data from CSV and generates a trend chart showing:
- Actual velocity achieved per sprint
- Planned/target velocity
- Moving average trend line
- Deviation from planned velocity

Helps program managers spot early warnings on delivery cadence and
identify when velocity dips and why.

Usage:
    python velocity_tracker.py --input velocity.csv --output velocity_trend.png

CSV Format:
    sprint,story_points_completed,planned_story_points
    Sprint 1,24,25
    Sprint 2,22,25
    Sprint 3,28,25
    Sprint 4,25,25

Author: Satya Praveen Vemuri
License: MIT
"""

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd


class VelocityTracker:
    """Track and visualize sprint velocity trends."""

    def __init__(self, input_file, output_file, window_size=3):
        """
        Initialize the tracker.

        Args:
            input_file (str): Path to input CSV file with velocity data
            output_file (str): Path where PNG chart will be saved
            window_size (int): Moving average window size (default: 3)
        """
        self.input_file = input_file
        self.output_file = output_file
        self.window_size = window_size
        self.velocity_df = None

    def load_data(self):
        """
        Load velocity data from CSV file.

        Expected CSV columns:
            - sprint: Sprint name/number (required)
            - story_points_completed: Actual velocity (required)
            - planned_story_points: Target/planned velocity (required)

        Raises:
            FileNotFoundError: If CSV file not found
            ValueError: If required columns missing or invalid data
        """
        try:
            self.velocity_df = pd.read_csv(self.input_file)
        except FileNotFoundError:
            print(f"Error: Input file '{self.input_file}' not found.")
            sys.exit(1)

        # Validate required columns
        required_cols = ["sprint", "story_points_completed", "planned_story_points"]
        missing_cols = [col for col in required_cols if col not in self.velocity_df.columns]
        if missing_cols:
            print(f"Error: Missing required columns: {missing_cols}")
            print(f"Available columns: {list(self.velocity_df.columns)}")
            sys.exit(1)

        # Validate data types
        try:
            self.velocity_df["story_points_completed"] = pd.to_numeric(self.velocity_df["story_points_completed"])
            self.velocity_df["planned_story_points"] = pd.to_numeric(self.velocity_df["planned_story_points"])
        except ValueError as e:
            print(f"Error: Invalid numeric data in CSV: {e}")
            sys.exit(1)

        # Calculate variance
        self.velocity_df["variance"] = self.velocity_df["story_points_completed"] - self.velocity_df["planned_story_points"]
        self.velocity_df["variance_pct"] = (self.velocity_df["variance"] / self.velocity_df["planned_story_points"] * 100).round(1)

        # Calculate moving average
        self.velocity_df["moving_avg"] = self.velocity_df["story_points_completed"].rolling(
            window=self.window_size,
            center=False
        ).mean()

        print(f"✓ Loaded velocity data for {len(self.velocity_df)} sprints from {self.input_file}")

    def generate_chart(self):
        """Generate and save the velocity trend chart."""
        fig, ax = plt.subplots(figsize=(14, 8))

        # Extract data
        sprints = range(len(self.velocity_df))
        actual = self.velocity_df["story_points_completed"]
        planned = self.velocity_df["planned_story_points"]
        moving_avg = self.velocity_df["moving_avg"]

        # Plot actual velocity
        ax.plot(
            sprints,
            actual,
            marker="o",
            linewidth=2.5,
            markersize=8,
            color="#2E86AB",
            label="Actual Velocity",
            zorder=3
        )

        # Plot planned velocity
        ax.plot(
            sprints,
            planned,
            marker="s",
            linewidth=2.5,
            markersize=7,
            color="#A23B72",
            linestyle="--",
            label="Planned Velocity",
            zorder=2
        )

        # Plot moving average
        ax.plot(
            sprints,
            moving_avg,
            marker="^",
            linewidth=2,
            markersize=6,
            color="#F18F01",
            linestyle=":",
            label=f"{self.window_size}-Sprint Moving Average",
            zorder=2
        )

        # Add shaded areas for deviation
        deviation_above = actual > planned
        deviation_below = actual < planned

        # Color positive variance (green) and negative variance (red)
        for i in sprints:
            if i < len(self.velocity_df):
                if actual.iloc[i] > planned.iloc[i]:
                    ax.axvspan(i - 0.3, i + 0.3, alpha=0.1, color="green", zorder=0)
                elif actual.iloc[i] < planned.iloc[i]:
                    ax.axvspan(i - 0.3, i + 0.3, alpha=0.1, color="red", zorder=0)

        # Configure axes
        ax.set_xlabel("Sprint", fontsize=12, weight="bold")
        ax.set_ylabel("Story Points", fontsize=12, weight="bold")
        ax.set_title("Sprint Velocity Trend Analysis", fontsize=14, weight="bold", pad=20)

        # Set x-axis labels
        sprint_labels = self.velocity_df["sprint"].tolist()
        ax.set_xticks(sprints)
        ax.set_xticklabels(sprint_labels, rotation=45, ha="right")

        # Add grid
        ax.grid(True, alpha=0.3, linestyle="--", axis="y")
        ax.set_axisbelow(True)

        # Set y-axis to start at 0
        min_velocity = min(actual.min(), planned.min())
        max_velocity = max(actual.max(), planned.max())
        ax.set_ylim(0, max_velocity * 1.15)

        # Add legend
        ax.legend(loc="upper left", fontsize=10, framealpha=0.95)

        # Add annotation for latest sprint
        if len(self.velocity_df) > 0:
            last_idx = len(self.velocity_df) - 1
            last_actual = actual.iloc[last_idx]
            last_planned = planned.iloc[last_idx]
            last_variance = self.velocity_df["variance_pct"].iloc[last_idx]

            annotation_text = (
                f"Latest: {last_actual:.0f} pts "
                f"(Target: {last_planned:.0f} pts, "
                f"Variance: {last_variance:+.1f}%)"
            )
            ax.text(
                0.99, 0.97,
                annotation_text,
                transform=ax.transAxes,
                fontsize=10,
                verticalalignment="top",
                horizontalalignment="right",
                bbox=dict(boxstyle="round", facecolor="lightyellow", alpha=0.8)
            )

        # Add reference lines
        avg_planned = planned.mean()
        avg_actual = actual.mean()

        ax.axhline(y=avg_planned, color="#A23B72", linestyle="--", alpha=0.4, linewidth=1, label=f"Avg Planned: {avg_planned:.1f}")
        ax.axhline(y=avg_actual, color="#2E86AB", linestyle="-", alpha=0.4, linewidth=1, label=f"Avg Actual: {avg_actual:.1f}")

        plt.tight_layout()

        # Save figure
        try:
            plt.savefig(self.output_file, dpi=300, bbox_inches="tight")
            print(f"✓ Velocity chart saved to {self.output_file}")
        except Exception as e:
            print(f"Error saving chart: {e}")
            sys.exit(1)

        plt.close()

    def print_summary(self):
        """Print velocity statistics and analysis."""
        print("\n" + "=" * 80)
        print("VELOCITY ANALYSIS SUMMARY")
        print("=" * 80)

        actual = self.velocity_df["story_points_completed"]
        planned = self.velocity_df["planned_story_points"]
        variance = self.velocity_df["variance"]
        variance_pct = self.velocity_df["variance_pct"]

        # Overall statistics
        print(f"\nOVERALL METRICS:")
        print(f"  Total Sprints Completed:     {len(self.velocity_df)}")
        print(f"  Average Actual Velocity:     {actual.mean():.1f} points")
        print(f"  Average Planned Velocity:    {planned.mean():.1f} points")
        print(f"  Average Variance:            {variance.mean():+.1f} points ({variance_pct.mean():+.1f}%)")

        # Trend analysis
        print(f"\nTREND ANALYSIS:")
        if len(actual) >= 2:
            recent_3 = actual.tail(3).mean()
            early_3 = actual.head(3).mean()
            trend = "IMPROVING" if recent_3 > early_3 else "DECLINING" if recent_3 < early_3 else "STABLE"
            print(f"  Last 3 Sprints Avg:          {recent_3:.1f} points")
            print(f"  First 3 Sprints Avg:         {early_3:.1f} points")
            print(f"  Trend:                       {trend}")

        # Consistency
        std_dev = actual.std()
        coefficient_of_variation = (std_dev / actual.mean()) * 100
        print(f"\nCONSISTENCY:")
        print(f"  Standard Deviation:          {std_dev:.1f} points")
        print(f"  Coefficient of Variation:    {coefficient_of_variation:.1f}%")
        if coefficient_of_variation < 15:
            consistency = "EXCELLENT (very predictable)"
        elif coefficient_of_variation < 25:
            consistency = "GOOD (reasonably predictable)"
        elif coefficient_of_variation < 40:
            consistency = "FAIR (somewhat variable)"
        else:
            consistency = "POOR (highly variable)"
        print(f"  Assessment:                  {consistency}")

        # Sprint-by-sprint detail
        print(f"\nSPRINT-BY-SPRINT DETAIL:")
        print(f"{'Sprint':<15} {'Actual':<10} {'Planned':<10} {'Variance':<15} {'Status':<10}")
        print("-" * 80)

        for idx, row in self.velocity_df.iterrows():
            sprint = row["sprint"]
            actual_val = row["story_points_completed"]
            planned_val = row["planned_story_points"]
            variance_val = row["variance"]
            variance_pct_val = row["variance_pct"]

            if variance_val > 0:
                status = "✓ EXCEEDED"
            elif variance_val == 0:
                status = "= MET"
            else:
                status = "✗ MISSED"

            variance_str = f"{variance_val:+.0f} ({variance_pct_val:+.1f}%)"
            print(f"{sprint:<15} {actual_val:<10.0f} {planned_val:<10.0f} {variance_str:<15} {status:<10}")

        # Insights
        print(f"\nINSIGHTS & RECOMMENDATIONS:")

        # Check for declining velocity
        if len(actual) >= 3:
            last_3_avg = actual.tail(3).mean()
            first_3_avg = actual.head(3).mean()
            if last_3_avg < first_3_avg * 0.85:
                print(f"  ⚠️  DECLINING VELOCITY: Latest 3 sprints {last_3_avg:.0f}pts vs first 3 sprints {first_3_avg:.0f}pts")
                print(f"      Possible causes: Team burnout, skill gaps, increasing complexity")
                print(f"      Recommendation: Review team capacity, identify blockers, adjust scope")

        # Check for high variability
        if coefficient_of_variation > 30:
            print(f"  ⚠️  HIGH VARIABILITY: Velocity swings {std_dev:.0f}pts from sprint to sprint")
            print(f"      Possible causes: Inconsistent scope, external dependencies, rework")
            print(f"      Recommendation: Better sprint planning, dependency management")

        # Check for consistent misses
        misses = (variance < 0).sum()
        if misses >= len(self.velocity_df) * 0.5:
            print(f"  ⚠️  CONSISTENT UNDERESTIMATION: {misses}/{len(self.velocity_df)} sprints missed targets")
            print(f"      Possible causes: Over-optimistic planning, hidden complexity")
            print(f"      Recommendation: Re-baseline planned velocity based on actual history")

        # Positive observations
        if coefficient_of_variation < 20 and last_3_avg >= first_3_avg * 0.95:
            print(f"  ✓  HEALTHY VELOCITY: Consistent delivery with stable/improving trend")
            print(f"      Team is well-calibrated and predictable")

        print("=" * 80 + "\n")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Track and visualize sprint velocity trends",
        epilog="Example: python velocity_tracker.py --input velocity.csv --output velocity_trend.png"
    )

    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Path to input CSV file with velocity data"
    )

    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Path where PNG chart will be saved"
    )

    parser.add_argument(
        "--window", "-w",
        type=int,
        default=3,
        help="Moving average window size (default: 3)"
    )

    args = parser.parse_args()

    # Create tracker
    tracker = VelocityTracker(args.input, args.output, args.window)

    # Load and process data
    print("Sprint Velocity Tracker")
    print("-" * 80)
    tracker.load_data()
    tracker.print_summary()

    # Generate chart
    print("Generating velocity chart...")
    tracker.generate_chart()
    print("\n✓ Done!")


if __name__ == "__main__":
    main()
