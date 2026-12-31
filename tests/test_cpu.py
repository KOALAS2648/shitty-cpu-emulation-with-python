"""Behavior tests for the small CPU emulator."""

import unittest

from cpu import CPU


class CPUTests(unittest.TestCase):
    def setUp(self):
        self.cpu = CPU()

    def test_registers_start_at_zero(self):
        self.assertEqual(self.cpu["r1"], 0)
        self.assertEqual(self.cpu["r2"], 0)
        self.assertEqual(self.cpu["eax"], 0)

    def test_register_assignment_and_copy(self):
        self.cpu["r1", 17]
        self.cpu.manipulate("0x01", "r2", "r1")
        self.assertEqual(self.cpu["r2"], 17)

    def test_store_register_to_memory_and_load_it_back(self):
        self.cpu["r1", 42]
        self.cpu.manipulate("0x02", "0x05", "r1")
        self.assertEqual(self.cpu.memory[5], 42)

        self.cpu.manipulate("0x02", "r2", "0x05")
        self.assertEqual(self.cpu["r2"], 42)

    def test_add_register_and_memory_operands(self):
        self.cpu["r1", 7]
        self.cpu.memory[5] = 4
        self.cpu.manipulate("0x10", "r1", "0x05")
        self.assertEqual(self.cpu["eax"], 11)

    def test_subtract_multiply_and_modulo(self):
        self.cpu["r1", 20]
        self.cpu["r2", 6]

        cases = [("0x11", 14), ("0x13", 120), ("0x14", 2)]
        for instruction, expected in cases:
            with self.subTest(instruction=instruction):
                self.cpu.manipulate(instruction, "r1", "r2")
                self.assertEqual(self.cpu["eax"], expected)

    def test_bitwise_operations_on_registers(self):
        self.cpu["r1", 0b1100]
        self.cpu["r2", 0b1010]

        cases = [("0x18", 0b1110), ("0x19", 0b0110), ("0x1A", 0b1000)]
        for instruction, expected in cases:
            with self.subTest(instruction=instruction):
                self.cpu.manipulate(instruction, "r1", "r2")
                self.assertEqual(self.cpu["eax"], expected)

    def test_not_operation(self):
        self.cpu["r1", 0]
        self.cpu.manipulate("0x1B", "r1")
        self.assertEqual(self.cpu["eax"], -1)

    def test_jump_updates_program_counter_only_when_flag_is_set(self):
        self.cpu.manipulate("0x30", 12)
        self.assertEqual(self.cpu.PC, 0)

        self.cpu.jump_flag = True
        self.cpu.manipulate("0x30", 12)
        self.assertEqual(self.cpu.PC, 12)

    def test_reset_clears_registers_memory_and_control_state(self):
        self.cpu["r1", 9]
        self.cpu.memory[5] = 99
        self.cpu.PC = 12
        self.cpu.jump_flag = True

        self.cpu.reset()

        self.assertEqual(self.cpu["r1"], 0)
        self.assertEqual(self.cpu["r2"], 0)
        self.assertEqual(self.cpu["eax"], 0)
        self.assertEqual(self.cpu.memory[5], 0)
        self.assertEqual(self.cpu.PC, 0)
        self.assertFalse(self.cpu.jump_flag)
    def test_that_the_stack_operations_work_properly_except_peek(self): #1C - 1E
        self.cpu["r1", 10]
        self.cpu["r2", 3]
        self.cpu.manipulate("0x1C", "r1")
        self.cpu.manipulate("0x1C", "r2")
        
        self.assertEqual(self.cpu.stack, [3, 10])

        self.cpu.manipulate("0x1D")
        self.assertEqual(self.cpu["eax"], 10)
        self.assertEqual(self.cpu.stack, [3])
if __name__ == "__main__":
    unittest.main()
