from design_pattern.pipeline_stage import PipelineStage


class OutputStage(PipelineStage):

    def process(self, data):
        text = data
        print(text)
        return text