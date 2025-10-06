from unittest import main, TestCase
import submission as sub


class Lab_07_01(TestCase):
    def test_lesson_01(self):
        for m in ["abcdefg", "abcde", "abc"]:
            self.assertIsNotNone(sub.lesson_1(m))

    def test_lesson_01_and_a_half(self):
        for m in ["abc123xyz", 'define "123"', "var g = 123;"]:
            self.assertIsNotNone(sub.lesson_1_and_a_half(m))

    def test_lesson_02(self):
        for m in ["cat.", "896.", "?=+."]:
            self.assertIsNotNone(sub.lesson_2(m))
        self.assertIsNone(sub.lesson_2("abc1"))

    def test_lesson_03(self):
        for m in ["can", "man", "fan"]:
            self.assertIsNotNone(sub.lesson_3(m))
        for m in ["dan", "ran", "pan"]:
            self.assertIsNone(sub.lesson_3(m))

    def test_lesson_04(self):
        for m in ["hog", "dog"]:
            self.assertIsNotNone(sub.lesson_4(m))
        self.assertIsNone(sub.lesson_4("bog"))

    def test_lesson_05(self):
        for m in ["Ana", "Bob", "Cpc"]:
            self.assertIsNotNone(sub.lesson_5(m))
        for m in ["aax", "bby", "ccz"]:
            self.assertIsNone(sub.lesson_5(m))

    def test_lesson_06(self):
        for m in ["wazzzzzup", "wazzzup"]:
            self.assertIsNotNone(sub.lesson_6(m))
        self.assertIsNone(sub.lesson_6("wazup"))

    def test_lesson_07(self):
        for m in ["aaaabcc", "aabbbbc", "aacc"]:
            self.assertIsNotNone(sub.lesson_7(m))
        self.assertIsNone(sub.lesson_7("a"))

    def test_lesson_08(self):
        for m in ["1 file found?", "2 files found?", "24 files found?"]:
            self.assertIsNotNone(sub.lesson_8(m))
        self.assertIsNone(sub.lesson_8("No files found."))

    def test_lesson_09(self):
        for m in ["1. abc", "2.  abc", "3.   abc"]:
            self.assertIsNotNone(sub.lesson_9(m))
        self.assertIsNone(sub.lesson_9("4.abc"))

    def test_lesson_10(self):
        self.assertIsNotNone(sub.lesson_10("Mission: successful"))
        for m in [
            "Last Mission: unsuccessful",
            "Next Mission: successful upon capture of target",
        ]:
            self.assertIsNone(sub.lesson_10(m))

    def test_lesson_11(self):
        self.assertEqual(
            sub.lesson_11("file_record_transcript.pdf"), "file_record_transcript"
        )
        self.assertEqual(sub.lesson_11("file_07241999.pdf"), "file_07241999")
        self.assertIsNone(sub.lesson_11("testfile_fake.pdf.tmp"))

    def test_lesson_12(self):
        self.assertEqual(sub.lesson_12("Jan 1987"), ("Jan 1987", "1987"))
        self.assertEqual(sub.lesson_12("May 1969"), ("May 1969", "1969"))
        self.assertEqual(sub.lesson_12("Aug 2011"), ("Aug 2011", "2011"))

    def test_lesson_13(self):
        self.assertEqual(sub.lesson_13("1280x720"), ("1280", "720"))
        self.assertEqual(sub.lesson_13("1920x1600"), ("1920", "1600"))
        self.assertEqual(sub.lesson_13("1024x768"), ("1024", "768"))

    def test_lesson_14(self):
        self.assertIsNotNone(sub.lesson_14("I love cats"))
        self.assertIsNotNone(sub.lesson_14("I love dogs"))
        self.assertIsNone(sub.lesson_14("I love logs"))
        self.assertIsNone(sub.lesson_14("I love cogs"))

    def test_lesson_15(self):
        self.assertIsNotNone(
            sub.lesson_15("The quick brown fox jumps over the lazy dog.")
        )
        self.assertIsNotNone(
            sub.lesson_15(
                "There were 614 instances of students getting 90.0% or above."
            )
        )
        self.assertIsNotNone(
            sub.lesson_15("The FCC had to censor the network for saying &$#*@!.")
        )


if __name__ == "__main__":
    main()
