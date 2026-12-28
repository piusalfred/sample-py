"""Small interactive dashboard over the sample data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    from {{ cookiecutter.package_name }}.pipeline import SAMPLE_VALUES, summarize

    return SAMPLE_VALUES, mo, summarize


@app.cell
def _(SAMPLE_VALUES, mo):
    size = mo.ui.slider(1, len(SAMPLE_VALUES), value=len(SAMPLE_VALUES), label="Values")
    size
    return (size,)


@app.cell
def _(SAMPLE_VALUES, mo, size, summarize):
    summary = summarize(SAMPLE_VALUES[: size.value])
    mo.hstack(
        [
            mo.stat(summary.minimum, label="Min"),
            mo.stat(round(summary.mean, 2), label="Mean"),
            mo.stat(summary.maximum, label="Max"),
        ]
    )


if __name__ == "__main__":
    app.run()
