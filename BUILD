# This rule creates a Python binary from your script.
# You can build it by running: blaze build :evergreen_test
load("//devtools/python/blaze:pytype.bzl", "pytype_strict_binary")

pytype_strict_binary(
    # The name of your binary target.
    name = "hello_git",
    # The source file(s) for the binary. The first source is the entry point.
    srcs = ["hello_git.py"],
    # Dependencies required by your script.
    deps = [
        "//testing/pybase",
        "//third_party/py/IPython:ipython-libs",
    ],
)
