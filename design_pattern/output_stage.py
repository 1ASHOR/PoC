from design_pattern.pipeline_stage import PipelineStage


class OutputStage(PipelineStage):

    def process(self, hate_probability):
        # convert to label
        label = "hate" if hate_probability >= 0.0075 else "not hate"
        print(hate_probability, label)
        return label