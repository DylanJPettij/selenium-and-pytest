
from unittest.mock import Mock
from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
import main as main_module
import unittest

#This is the test suite for the weather function
class TestGetWeather(unittest.TestCase):

    def setUp(self):
        self.mock_driver = Mock(spec = webdriver.Chrome)

    def test_valid_zipcode_input(self):
        mock_element = Mock()
        mock_element.text = "70"
        self.mock_driver.find_element.return_value = mock_element
        
        result = main_module.getWeather(self.mock_driver, "46140")
        
        self.mock_driver.get.assert_called_once_with(
            "https://www.wunderground.com/weather/us/in/46140"
        )

        result = main_module.getWeather(self.mock_driver, 46140)
        print(result)
        assert type(result) == int
        assert result <= 200 and result >= -200
        self.assertEqual(result,70)

    def test_weather_negative_temperature(self):
        mock_element = Mock()
        mock_element.text = "65"
        self.mock_driver.find_element.return_value = mock_element
        
        result = main_module.getWeather(self.mock_driver, "46201")
        print(result)
        self.assertEqual(result,65)
    
    def test_element_not_found(self):
        self.mock_driver.find_element.side_affect = NoSuchElementException("Element not found")
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertIsNone(result)

    def test_non_numeric_temperature(self):
        mock_element = Mock()
        mock_element.text = "N/A"

        self.mock_driver.find_element.return_value = mock_element
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertIsNone(result)

    def test_empty_temperature_text(self):
        mock_element = Mock()
        mock_element.text = ""
        self.mock_driver.find_element.return_value = mock_element
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertIsNone(result)
    
    def test_webdriver_exception(self):
        self.mock_driver.get.side_effect = WebDriverException("Connection error")
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertIsNone(result)

    def test_general_exception(self):
        self.mock_driver.find_element.side_effect = Exception("Unexpected error")    
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertIsNone(result)
   
    def test_temperature_with_leading_zeros(self):
        mock_element = Mock()
        mock_element.text = "04"
        self.mock_driver.find_element.return_value = mock_element
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertEqual(result,4)


    def test_three_digit_temperature(self):
        mock_element = Mock()
        mock_element.text = "105"
        self.mock_driver.find_element.return_value = mock_element
        result = main_module.getWeather(self.mock_driver, "46140")
        self.assertEqual(result, 105)

            