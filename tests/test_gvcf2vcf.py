from src.gvcf2vcf import build_output_path


def test_build_output_path():
    result = build_output_path(
        "s3://pipeline-v3.0/batch260625/TUBE1/gvcf/TUBE1.batch260625.hg19.g.vcf.gz",
        "batch260625",
        "TUBE1",
    )

    assert "called.filtered.hg19.vcf.gz" in result
