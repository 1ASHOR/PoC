from design_pattern.pipeline_stage import PipelineStage
from ml_model.roberta import Roberta


class ModelStage(PipelineStage):
    def __init__(self, model: Roberta):
        self.model = model

    def process(self, text):
        hate_probability = self.model.predict(text)
        return hate_probability