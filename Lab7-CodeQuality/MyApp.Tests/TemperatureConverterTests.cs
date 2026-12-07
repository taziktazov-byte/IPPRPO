using Xunit;

namespace MyApp.Tests
{
    public class TemperatureConverterTests
    {
        private readonly TemperatureConverter _sut = new();

        [Theory]
        [InlineData(0, 32)]
        [InlineData(100, 212)]
        [InlineData(-40, -40)]
        [InlineData(37, 98.6)]
        public void CelsiusToFahrenheit_KnownPoints_ReturnsExpected(
            double celsius, double expected)
        {
            var result = _sut.CelsiusToFahrenheit(celsius);

            Assert.Equal(expected, result, 10);
        }

        [Fact]
        public void CelsiusToFahrenheit_BelowAbsoluteZero_Throws()
        {
            Assert.Throws<ArgumentOutOfRangeException>(
                () => _sut.CelsiusToFahrenheit(-273.16));
        }

        [Fact]
        public void CelsiusToFahrenheit_NaN_Throws()
        {
            Assert.Throws<ArgumentException>(
                () => _sut.CelsiusToFahrenheit(double.NaN));
        }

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

        [Fact]
        public void FahrenheitToCelsius_NaN_Throws()
        {
            Assert.Throws<ArgumentException>(
                () => _sut.FahrenheitToCelsius(double.NaN));
        }

        [Theory]
        [InlineData(-40)]
        [InlineData(0)]
        [InlineData(36.6)]
        public void RoundTrip_ReturnsOriginalValue(double celsius)
        {
            var fahrenheit = _sut.CelsiusToFahrenheit(celsius);

            Assert.Equal(celsius, _sut.FahrenheitToCelsius(fahrenheit), 10);
        }
    }
}
