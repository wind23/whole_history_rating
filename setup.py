import glob

from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext


__version__ = "2.2.0"

ext_modules = [
    Pybind11Extension(
        "whr_core",
        glob.glob("src/*.cc"),
        define_macros=[("VERSION_INFO", __version__)],
    ),
]

setup(
    version=__version__,
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
    zip_safe=False,
)
