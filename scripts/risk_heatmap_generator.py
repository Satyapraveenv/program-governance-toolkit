#!/usr/bin/env python3
"""
Risk Heatmap Generator

Reads a CSV of program risks and generates a visual heatmap showing
risks plotted by Likelihood (X-axis) and Impact (Y-axis).

The heatmap helps executives visualize risk landscape and prioritize
mitigation efforts.

Usage:
    python risk_heatmap_generator.py --input risks.csv --output risk_heatmap.png

CSV Format:
    description,likelihood,impact,owner,status
    Supply chain delay,0.7,0.9,John Doe,Active
    Team attrition,0.4,0.8,Jane Smith,Mitigating
    Scope creep,0.9,0.6,Program Manager,Monitoring

Author: Satya Praveen Vemuri
License: MIT
"""

import argparse
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd


class RiskHeatmapGenerator:
    """Generate risk heatmap visualization from CSV data."""

    # Risk severity color mapping
    SEVERITY_COLORS = {
        "critical": "#8B0000",      # Dark red
        "high": "#FF4500",          # Orange red
        "medium": "#FFD700",        # Gold
        "low": "#90EE90"            # Light green
    }

    def __init__(self, input_file, output_file):
        """
        Initialize the generator.

        Args:
            input_file (str): Path to input CSV file with risk data
            output_file (str): Path where PNG heatmap will be saved
        """
        self.input_file = input_file
        self.output_file = output_file
        self.risks_df = None

    def load_data(self):
        """
        Load risks from CSV file.

        Expected CSV columns:
            - description: Risk description (required)
            - likelihood: Likelihood score 0.0-1.0 (required)
            - impact: Impact score 0.0-1.0 (required)
            - owner: Risk owner name (optional)
            - status: Risk status (optional)

        Raises:
            FileNotFoundError: If CSV file not found
            ValueError: If required columns missing or invalid data
        """
        try:
            self.risks_df = pd.read_csv(self.input_file)
        except FileNotFoundError:
            print(f"Error: Input file '{self.input_file}' not found.")
            sys.exit(1)

        # Validate required columns
        required_cols = ["description", "likelihood", "impact"]
        missing_cols = [col for col in required_cols if col not in self.risks_df.columns]
        if missing_cols:
            print(f"Error: Missing required columns: {missing_cols}")
            print(f"Available columns: {list(self.risks_df.columns)}")
            sys.exit(1)

        # Validate data types and ranges
        try:
            self.risks_df["likelihood"] = pd.to_numeric(self.risks_df["likelihood"])
            self.risks_df["impact"] = pd.to_numeric(self.risks_df["impact"])

            # Check ranges
            if (self.risks_df["likelihood"] < 0).any() or (self.risks_df["likelihood"] > 1).any():
                print("Error: Likelihood values must be between 0.0 and 1.0")
                sys.exit(1)
            if (self.risks_df["impact"] < 0).any() or (self.risks_df["impact"] > 1).any():
                print("Error: Impact values must be between 0.0 and 1.0")
                sys.exit(1)
        except ValueError as e:
            print(f"Error: Invalid numeric data in CSV: {e}")
            sys.exit(1)

        # Calculate risk score (likelihood × impact)
        self.risks_df["risk_score"] = self.risks_df["likelihood"] * self.risks_df["impact"]

        print(f"✓ Loaded {len(self.risks_df)} risks from {self.input_file}")

    def calculate_severity(self, risk_score):
        """
        Determine risk severity based on risk score.

        Risk Score = Likelihood × Impact

        Args:
            risk_score (float): Risk score (0.0-1.0)

        Returns:
            str: Severity level (critical, high, medium, low)
        """
        if risk_score >= 0.6:
            return "critical"
        elif risk_score >= 0.35:
            return "high"
        elif risk_score >= 0.15:
            return "medium"
        else:
            return "low"

    def generate_heatmap(self):
        """Generate and save the risk heatmap visualization."""
        fig, ax = plt.subplots(figsize=(12, 9))

        # Create background quadrants
        self._draw_quadrants(ax)

        # Extract data
        likelihoods = self.risks_df["likelihood"]
        impacts = self.risks_df["impact"]
        descriptions = self.risks_df["description"]
        risk_scores = self.risks_df["risk_score"]

        # Calculate bubble sizes based on risk score
        # Normalize to reasonable bubble sizes (100-1000 points)
        bubble_sizes = 100 + (risk_scores * 900)

        # Color code by severity
        colors = [self.SEVERITY_COLORS[self.calculate_severity(score)] for score in risk_scores]

        # Create scatter plot
        scatter = ax.scatter(
            likelihoods,
            impacts,
            s=bubble_sizes,
            c=colors,
            alpha=0.6,
            edgecolors="black",
            linewidth=2
        )

        # Add risk labels
        for i, description in enumerate(descriptions):
            # Truncate long descriptions
            label = description[:30] + "..." if len(description) > 30 else description
            ax.annotate(
                label,
                (likelihoods[i], impacts[i]),
                fontsize=8,
                ha="center",
                va="center",
                weight="bold"
            )

        # Configure axes
        ax.set_xlim(-0.05, 1.05)
        ax.set_ylim(-0.05, 1.05)
        ax.set_xlabel("Likelihood", fontsize=12, weight="bold")
        ax.set_ylabel("Impact", fontsize=12, weight="bold")
        ax.set_title("Program Risk Heatmap", fontsize=14, weight="bold", pad=20)

        # Add grid
        ax.grid(True, alpha=0.3, linestyle="--")
        ax.set_axisbelow(True)

        # Add tick marks at 25%, 50%, 75%
        ax.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
        ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
        ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
        ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])

        # Add legend
        legend_elements = [
            mpatches.Patch(facecolor=self.SEVERITY_COLORS["critical"], edgecolor="black", label="Critical (≥60%)"),
            mpatches.Patch(facecolor=self.SEVERITY_COLORS["high"], edgecolor="black", label="High (35-59%)"),
            mpatches.Patch(facecolor=self.SEVERITY_COLORS["medium"], edgecolor="black", label="Medium (15-34%)"),
            mpatches.Patch(facecolor=self.SEVERITY_COLORS["low"], edgecolor="black", label="Low (<15%)")
        ]
        ax.legend(handles=legend_elements, loc="upper left", fontsize=10)

        # Add risk score reference text
        ax.text(
            0.02, 0.98,
            "Bubble size = Risk Score (Likelihood × Impact)",
            transform=ax.transAxes,
            fontsize=9,
            verticalalignment="top",
            bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5)
        )

        plt.tight_layout()

        # Save figure
        try:
            plt.savefig(self.output_file, dpi=300, bbox_inches="tight")
            print(f"✓ Risk heatmap saved to {self.output_file}")
        except Exception as e:
            print(f"Error saving heatmap: {e}")
            sys.exit(1)

        plt.close()

    def _draw_quadrants(self, ax):
        """
        Draw background quadrants on the risk heatmap.

        Quadrants:
        - Top-right: High Risk (High Likelihood × High Impact)
        - Top-left: Medium Risk (Low Likelihood × High Impact)
        - Bottom-right: Medium Risk (High Likelihood × Low Impact)
        - Bottom-left: Low Risk (Low Likelihood × Low Impact)
        """
        # High Impact, High Likelihood (Top-right) - Critical
        ax.add_patch(mpatches.Rectangle((0.5, 0.5), 0.5, 0.5, alpha=0.15, facecolor="red"))

        # High Impact, Low Likelihood (Top-left) - Monitor
        ax.add_patch(mpatches.Rectangle((0, 0.5), 0.5, 0.5, alpha=0.1, facecolor="yellow"))

        # Low Impact, High Likelihood (Bottom-right) - Active
        ax.add_patch(mpatches.Rectangle((0.5, 0), 0.5, 0.5, alpha=0.1, facecolor="yellow"))

        # Low Impact, Low Likelihood (Bottom-left) - Aware
        ax.add_patch(mpatches.Rectangle((0, 0), 0.5, 0.5, alpha=0.05, facecolor="green"))

        # Add quadrant labels
        ax.text(0.75, 0.75, "CRITICAL", ha="center", va="center", fontsize=11, weight="bold", alpha=0.3)
        ax.text(0.25, 0.75, "MONITOR", ha="center", va="center", fontsize=11, weight="bold", alpha=0.2)
        ax.text(0.75, 0.25, "MANAGE", ha="center", va="center", fontsize=11, weight="bold", alpha=0.2)
        ax.text(0.25, 0.25, "ACCEPT", ha="center", va="center", fontsize=11, weight="bold", alpha=0.2)

    def print_summary(self):
        """Print summary statistics of risks."""
        print("\n" + "=" * 70)
        print("RISK SUMMARY")
        print("=" * 70)

        # Count by severity
        severity_counts = {}
        for score in self.risks_df["risk_score"]:
            severity = self.calculate_severity(score)
            severity_counts[severity] = severity_counts.get(severity, 0) + 1

        print(f"\nRisks by Severity:")
        for severity in ["critical", "high", "medium", "low"]:
            count = severity_counts.get(severity, 0)
            print(f"  {severity.upper():10s}: {count:2d} risks")

        # Top 5 risks
        print(f"\nTop 5 Risks (by score):")
        top_risks = self.risks_df.nlargest(5, "risk_score")
        for idx, (_, risk) in enumerate(top_risks.iterrows(), 1):
            score = risk["risk_score"]
            likelihood = risk["likelihood"]
            impact = risk["impact"]
            print(f"  {idx}. {risk['description'][:40]}")
            print(f"     Score: {score:.2f} (Likelihood: {likelihood:.1%} × Impact: {impact:.1%})")

        # Average risk score
        avg_score = self.risks_df["risk_score"].mean()
        print(f"\nAverage Risk Score: {avg_score:.2f}")

        # Recommendation
        critical_count = severity_counts.get("critical", 0)
        if critical_count > 0:
            print(f"\n⚠️  WARNING: {critical_count} CRITICAL risk(s) require immediate mitigation!")
        else:
            high_count = severity_counts.get("high", 0)
            if high_count > 0:
                print(f"\n⚠️  NOTE: {high_count} HIGH risk(s) require active mitigation")

        print("=" * 70 + "\n")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Generate a risk heatmap from CSV risk data",
        epilog="Example: python risk_heatmap_generator.py --input risks.csv --output heatmap.png"
    )

    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Path to input CSV file with risk data"
    )

    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Path where PNG heatmap will be saved"
    )

    args = parser.parse_args()

    # Create generator
    generator = RiskHeatmapGenerator(args.input, args.output)

    # Load and process data
    print("Risk Heatmap Generator")
    print("-" * 70)
    generator.load_data()
    generator.print_summary()

    # Generate heatmap
    print("Generating heatmap...")
    generator.generate_heatmap()
    print("\n✓ Done!")


if __name__ == "__main__":
    main()
