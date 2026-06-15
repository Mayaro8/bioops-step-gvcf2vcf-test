from pathlib import Path


def build_output_path(input_gvcf: str, batch_id: str, tube_id: str) -> str:
    input_path = Path(input_gvcf)

    if not input_path.name.endswith(".g.vcf.gz"):
        raise ValueError("Input must be a .g.vcf.gz file")

    return f"s3://pipeline-v3.0/{batch_id}/{tube_id}/vcf/{tube_id}.{batch_id}.called.filtered.hg19.vcf.gz"
