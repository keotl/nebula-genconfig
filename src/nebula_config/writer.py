import logging
import os
import os.path

from nebula_config.generators.types import OutputFile


class OutputFileWriter(object):

    def __init__(self, output_dir: str):
        self._output_dir = output_dir
        self._logger = logging.getLogger(self.__class__.__name__)

    def write(self, file: OutputFile):
        filename = os.path.join(self._output_dir, file.filename)
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        self._logger.info(f"Writing {filename}")

        with open(filename, "w") as f:
            f.write(file.content)

        if file.exec:
            os.chmod(filename, 0o750)
        else:
            os.chmod(filename, 0o640)
