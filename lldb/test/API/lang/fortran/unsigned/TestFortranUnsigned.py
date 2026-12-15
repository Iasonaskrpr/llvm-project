"""
Tests that the unsigned intrinsic type with different byte sizes works as expected.
"""

import lldbsuite.test.lldbutil as lldbutil
from lldbsuite.test.decorators import *
from lldbsuite.test.lldbtest import *

import lldb


@requiresFortranCompiler
class FortranTestReal(TestBase):
    def test_fortran_real(self):
        """Tests if the Unsigned returns the correct values, type name and size."""
        self.build()
        self.main_source_file = lldb.SBFileSpec("unsigned.f90")
        target, process, thread, bkpt = lldbutil.run_to_source_breakpoint(
            self, "! Breakpoint here", self.main_source_file
        )

        frame = thread.GetFrameAtIndex(0)

        checks = [
            ("u1", "UNSIGNED(KIND=1)", 1, "200"),
            ("u2", "UNSIGNED(KIND=2)", 2, "60000"),
            ("u4", "UNSIGNED(KIND=4)", 4, "4000000000"),
            ("u8", "UNSIGNED(KIND=8)", 8, "18000000000000000000"),
        ]

        for name, type_name, size, value in checks:
            var = frame.FindVariable(name)
            self.assertSuccess(var.GetError(), "Failed to fetch {name}")
            self.assertEqual(var.GetTypeName(), type_name)
            self.assertEqual(var.GetByteSize(), size)
            self.assertEqual(var.GetValue(), value)
