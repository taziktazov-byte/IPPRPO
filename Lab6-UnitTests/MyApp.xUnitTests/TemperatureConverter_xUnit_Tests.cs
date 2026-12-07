using System;
using MyApp;
using Xunit;

namespace MyApp.xUnitTests
{
    /// <summary>
    /// Тесты конвертера температур (вариант 2) в xUnit.
    /// </summary>
    public class TemperatureConverter_xUnit_Tests
    {
        private readonly TemperatureConverter _sut = new();

        // --- Эталонные точки ---

        [Fact]
        public void CelsiusToFahrenheit_Zero_Returns32()
        {
            // Arrange
            const double celsius = 0;

            // Act
            var result = _sut.CelsiusToFahrenheit(celsius);

            // Assert
            Assert.Equal(32.0, result, 10);
        }

        [Fact]
        public void CelsiusToFahrenheit_Hundred_Returns212()
        {
            const double celsius = 100;

            var result = _sut.CelsiusToFahrenheit(celsius);

            Assert.Equal(212.0, result, 10);
        }

        [Fact]
        public void CelsiusToFahrenheit_MinusForty_ReturnsMinusForty()
        {
            // Точка, в которой шкалы совпадают: -40 °C = -40 °F
            const double celsius = -40;

            var result = _sut.CelsiusToFahrenheit(celsius);

            Assert.Equal(-40.0, result, 10);
        }

        [Fact]
        public void CelsiusToFahrenheit_BodyTemperature_Returns98Point6()
        {
            const double celsius = 37;

            var result = _sut.CelsiusToFahrenheit(celsius);

            Assert.Equal(98.6, result, 10);
        }

        // --- Граничные значения ---

        [Fact]
        public void CelsiusToFahrenheit_AbsoluteZero_ReturnsMinus459Point67()
        {
            // Нижняя допустимая граница: -273.15 °C = -459.67 °F
            var result =
                _sut.CelsiusToFahrenheit(TemperatureConverter.AbsoluteZeroCelsius);

            Assert.Equal(-459.67, result, 10);
        }

        [Fact]
        public void CelsiusToFahrenheit_BelowAbsoluteZero_ThrowsArgumentOutOfRange()
        {
            const double belowAbsoluteZero = -273.16;

            var ex = Assert.Throws<ArgumentOutOfRangeException>(
                () => _sut.CelsiusToFahrenheit(belowAbsoluteZero));

            Assert.Equal("celsius", ex.ParamName);
        }

        [Fact]
        public void CelsiusToFahrenheit_NaN_ThrowsArgumentException()
        {
            Assert.Throws<ArgumentException>(
                () => _sut.CelsiusToFahrenheit(double.NaN));
        }

        // --- Параметризованный тест ---

        [Theory]
        [InlineData(0, 32)]
        [InlineData(100, 212)]
        [InlineData(-40, -40)]
        [InlineData(37, 98.6)]
        [InlineData(20, 68)]
        [InlineData(1_000, 1_832)]
        public void CelsiusToFahrenheit_TableOfValues_ReturnsExpected(
            double celsius, double expected)
        {
            var result = _sut.CelsiusToFahrenheit(celsius);

            Assert.Equal(expected, result, 10);
        }

        // --- Обратное преобразование ---

        [Theory]
        [InlineData(32, 0)]
        [InlineData(212, 100)]
        [InlineData(-40, -40)]
        public void FahrenheitToCelsius_KnownPoints_ReturnsExpected(
            double fahrenheit, double expected)
        {
            var result = _sut.FahrenheitToCelsius(fahrenheit);

            Assert.Equal(expected, result, 10);
        }

        [Theory]
        [InlineData(-273.15)]
        [InlineData(-40)]
        [InlineData(0)]
        [InlineData(36.6)]
        [InlineData(1_000)]
        public void RoundTrip_CelsiusToFahrenheitAndBack_ReturnsOriginal(double celsius)
        {
            var fahrenheit = _sut.CelsiusToFahrenheit(celsius);
            var back = _sut.FahrenheitToCelsius(fahrenheit);

            Assert.Equal(celsius, back, 10);
        }
    }
}
