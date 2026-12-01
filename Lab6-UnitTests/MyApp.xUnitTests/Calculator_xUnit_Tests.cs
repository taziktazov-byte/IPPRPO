using System;
using MyApp;
using Xunit;

namespace MyApp.xUnitTests
{
    public class Calculator_xUnit_Tests
    {
        [Fact]
        public void Add_ReturnsCorrectSum()
        {
            // Arrange
            var sut = new Calculator();

            // Act
            var result = sut.Add(2, 3);

            // Assert
            Assert.Equal(5, result);
        }

        [Fact]
        public void Divide_ByZero_ThrowsException()
        {
            var sut = new Calculator();

            var ex = Assert.Throws<DivideByZeroException>(() => sut.Divide(10, 0));

            Assert.Equal("Cannot divide by zero.", ex.Message);
        }
    }
}
