import unittest
import main as main_module


class TestCalculator(unittest.TestCase):
    
    def test_addition(self):
        result = main_module.calculator(5,4,"+")
        self.assertEqual(result,9)
        
    def test_subtraction(self):
        result = main_module.calculator(4,4,"-")
        self.assertEqual(result,0)

    def test_multiplication(self):
        result = main_module.calculator(3,9,"*")
        self.assertEqual(result,27)
    
    def test_division(self):
        result = main_module.calculator(16,4,"/")
        self.assertEqual(result,4)
    
    #should return None if divide by zero is attempted
    def test_divide_by_zero(self):
        result = main_module.calculator(5,0,"/")
        self.assertEqual(result,None)
    
    #testing invalid inputs
    def test_wrong_input_symbol(self):
        result = main_module.calculator(5,1,"#")
        self.assertEqual(result,None)
    
    def test_wrong_input_x(self):
        result = main_module.calculator("f",1,"+")
        self.assertEqual(result,None)

    def test_wrong_input_y(self):
        result = main_module.calculator(4,"f","+")
        self.assertEqual(result,None)

    #testing negative number inputs
    def test_negative_x(self):
        result = main_module.calculator(-16,4,"-")
        self.assertEqual(result,-20)    
    
    def test_negative_y(self):
        result = main_module.calculator(-4,-4,"*")
        self.assertEqual(result,16)    
    
    #test float result
    def test_float_result(self):
        result = main_module.calculator(3,9,"/")
        self.assertAlmostEqual(result,.33333,places=5)    

    #test zero opperations
    def test_zero_opperations(self):
        self.assertEqual(main_module.calculator(0,5,"+"),5)
        self.assertEqual(main_module.calculator(5, 0, '+'), 5)
        self.assertEqual(main_module.calculator(0, 0, '*'), 0)
        self.assertEqual(main_module.calculator(0, 5, '/'), 0)



            