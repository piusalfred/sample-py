"""Exploratory analysis of the sample data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    from {{ cookiecutter.package_name }}.pipeline import SAMPLE_VALUES, summarize

    return SAMPLE_VALUES, mo, summarize


@app.cell
def _(SAMPLE_VALUES, mo, summarize):
    summary = summarize(SAMPLE_VALUES)
    mo.md(f"**{summary.count}** values, mean **{summary.mean:.2f}**")
    return (summary,)


@app.cell
def _(summary):
    print(summary)


if __name__ == "__main__":
    app.run()
