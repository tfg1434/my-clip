import marimo

__generated_with = "0.23.8"
app = marimo.App()

with app.setup:
    from img2dataset import download
    import shutil
    import os


@app.cell
def _():
    output_dir = os.path.abspath("data")
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    download(
        processes_count=16,
        thread_count=32,
        url_list="kaggle/part-00000-5b54c5d5-bbcf-484d-a2ce-0d6f73df1a36-c000.snappy.parquet",
        image_size=256,
        output_folder=output_dir,
        output_format="webdataset",
        input_format="parquet",
        url_col="URL",
        caption_col="TEXT",
        enable_wandb=True,
        number_sample_per_shard=1000,
        distributor="multiprocessing",
    )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
