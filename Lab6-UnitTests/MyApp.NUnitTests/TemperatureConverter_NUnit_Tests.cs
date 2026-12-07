using System;
using MyApp;
using NUnit.Framework;

namespace MyApp.NUnitTests
{
    /// <summary>
    /// Те же тесты конвертера температур (вариант 2), но на NUnit.
    /// </summary>
    [TestFixture]
    public class TemperatureConverter_NUnit_Tests
    {
        private TemperatureConverter _sut = null!;

        [SetUp]
        public void SetUp()
        {
            _sut = new TemperatureConverter();
        }

        // --- Эталонные точки ---

        [Test]
        public void CelsiusToFahrenheit_Zero_ShouldReturn32()
        {
            // Arrange
            const double celsius = 0;

            // Act
            var result = _sut.CelsiusToFahrenheit(celsius);

            // Assert
            Assert.That(result, Is.EqualTo(32.0).Within(1e-10));
        }

        [Test]
        public void CelsiusToFahrenheit_Hundred_ShouldReturn212()
        {
            var result = _sut.CelsiusToFahrenheit(100);

            Assert.That(result, Is.EqualTo(212.0).Within(1e-10));
        }

        [Test]
        public void CelsiusToFahrenheit_MinusForty_ShouldReturnMinusForty()
        {
            var result = _sut.CelsiusToFahrenheit(-40);

            Assert.That(result, Is.EqualTo(-40.0).Within(1e-10));
        }

        [Test]
        public void CelsiusToFahrenheit_BodyTemperature_ShouldReturn98Point6()
        {
            var result = _sut.CelsiusToFahrenheit(37);

            Assert.That(result, Is.EqualTo(98.6).Within(1e-10));
        }

        // --- Граничные значения ---

        [Test]
        public void CelsiusToFahrenheit_AbsoluteZero_ShouldReturnMinus459Point67()
        {
            var result =
                _sut.CelsiusToFahrenheit(TemperatureConverter.AbsoluteZeroCelsius);

            Assert.That(result, Is.EqualTo(-459.67).Within(1e-10));
        }

        [Test]
        public void CelsiusToFahrenheit_BelowAbsoluteZero_ShouldThrow()
        {
            var ex = Assert.Throws<ArgumentOutOfRangeException>(
                () => _sut.CelsiusToFahrenheit(-273.16));

            Assert.That(ex!.ParamName, Is.EqualTo("celsius"));
        }

        [Test]
        public void CelsiusToFahrenheit_NaN_ShouldThrow()
        {
            Assert.Throws<ArgumentException>(
                () => _sut.CelsiusToFahrenheit(double.NaN));
        }

        // --- Параметризованные тесты ---

        [TestCase(0, 32)]
        [TestCase(100, 212)]
        [TestCase(-40, -40)]
        [TestCase(37, 98.6)]
        [TestCase(20, 68)]
        [TestCase(1000, 1832)]
        public void CelsiusToFahrenheit_TableOfValues_ShouldReturnExpected(
            double celsius, double expected)
        {
            var result = _sut.CelsiusToFahrenheit(celsius);

            Assert.That(result, Is.EqualTo(expected).Within(1e-10));
        }

        [TestCase(32, 0)]
        [TestCase(212, 100)]
        [TestCase(-40, -40)]
        public void FahrenheitToCelsius_KnownPoints_ShouldReturnExpected(
            double fahrenheit, double expected)
        {
            var result = _sut.FahrenheitToCelsius(fahrenheit);

            Assert.That(result, Is.EqualTo(expected).Within(1e-10));
        }

        [TestCase(-273.15)]
        [TestCase(-40)]
        [TestCase(0)]
        [TestCase(36.6)]
        [TestCase(1000)]
        public void RoundTrip_ShouldReturnOriginalValue(double celsius)
        {
            var fahrenheit = _sut.CelsiusToFahrenheit(celsius);
            var back = _sut.FahrenheitToCelsius(fahrenheit);

            Assert.That(back, Is.EqualTo(celsius).Within(1e-10));
        }
    }
}
