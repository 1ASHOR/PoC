from design_pattern.pipeline_stage import PipelineStage


class FilterStage(PipelineStage):
    def process(self, data):
        text = data.strip()
        if not text:
            raise Exception('Please enter some text.')
        return text