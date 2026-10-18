import unittest
from decimal import Decimal


class TestDriver(unittest.TestCase):

    def setUp(self):
        Driver.total_drivers = 0
        Driver.company_credit = Decimal('0')

    def test_initial_state(self):
        driver = Driver('Reza123', (5, 10))

        self.assertEqual(driver.username, 'Reza123')
        self.assertEqual(driver.position, (5, 10))
        self.assertEqual(driver.status, 'FREE')
        self.assertEqual(driver.credit, Decimal('0'))
        self.assertIsNone(driver.cost)
        self.assertIsNone(driver.destination)

    def test_assign_order(self):
        driver = Driver('Ali123', (1, 2))

        result = driver.assign_order(
            Decimal('100'), (3, 4)
        )

        self.assertTrue(result)
        self.assertEqual(driver.status, 'BUSY')
        self.assertEqual(driver.cost, Decimal('100'))
        self.assertEqual(driver.destination, (3, 4))

    def test_deliver(self):
        driver = Driver('Ali123', (1, 2))
        driver.assign_order(Decimal('100'), (3, 4))

        result = driver.deliver()

        self.assertEqual(result[0], 'Ali123')
        self.assertEqual(driver.position, (4, 3))
        self.assertEqual(driver.status, 'FREE')
        self.assertEqual(driver.credit, Decimal('80'))
        self.assertEqual(
            Driver.company_credit, Decimal('10')
        )

    def test_error(self):
        driver = Driver('Ali123', (1, 2))

        with self.assertRaises(ValueError):
            driver.assign_order(Decimal('0'), (3, 4))

    # Bug test 1: Check final position
    def test_deliver_position(self):
        driver = Driver('Ali123', (1, 2))
        driver.assign_order(Decimal('100'), (3, 4))

        driver.deliver()

        self.assertEqual(driver.position, (3, 4))

    # Bug test 2: Check order information is cleared
    def test_deliver_clears_order(self):
        driver = Driver('Ali123', (1, 2))
        driver.assign_order(Decimal('100'), (3, 4))

        driver.deliver()

        self.assertIsNone(driver.cost)
        self.assertIsNone(driver.destination)


if __name__ == '__main__':
    unittest.main()
