from PyQt6.QtWidgets import QApplication

from gui.homepage import Homepage
from design_pattern.pipeline import Pipeline
from design_pattern.filter_stage import FilterStage


def main():
    app = QApplication([])
    # Initialize design_pattern
    pipeline = Pipeline(FilterStage())

    # Launch GUI application and pass pipeline instance
    application = Homepage(pipeline)
    application.show()

    app.exec()


if __name__ == '__main__':
    main()
