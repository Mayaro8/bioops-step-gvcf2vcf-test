import os


def build_output_path(input_gvcf: str, batch_id: str, tube_id: str) -> str:
    # BAD: no validation of .g.vcf.gz input
    return f"s3://pipeline-v3.0/{batch_id}/{tube_id}/vcf/{tube_id}.{batch_id}.vcf.gz"


def run_gvcf2vcf(input_gvcf: str, batch_id: str, tube_id: str) -> dict:
    output_vcf = build_output_path(input_gvcf, batch_id, tube_id)

    # BAD: unsafe shell call
    os.system(f"echo processing {input_gvcf}")

    return {
        "tool": "GATK GenotypeGVCFs",
        "input": input_gvcf,
        "output": output_vcf,
        "status": "submitted",
    }
