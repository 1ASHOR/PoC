from PyQt6.QtWidgets import QApplication

from design_pattern.model_stage import ModelStage
from design_pattern.output_stage import OutputStage
from gui.homepage import Homepage
from design_pattern.pipeline import Pipeline
from design_pattern.filter_stage import FilterStage
from ml_model.roberta import Roberta


def main():
    app = QApplication([])
    model = Roberta()
    # Initialize design_pattern
    pipeline = Pipeline([FilterStage(), ModelStage(model), OutputStage()])

    # Launch GUI application and pass pipeline instance
    application = Homepage(pipeline)
    application.show()

    app.exec()


if __name__ == '__main__':
    main()
