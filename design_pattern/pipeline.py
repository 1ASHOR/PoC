class Pipeline:
    def __init__(self, stages):
        self.stages = stages

    def run(self, input_text):
        data = input_text
        for stage in self.stages:
            data = stage.process(data)
        return data