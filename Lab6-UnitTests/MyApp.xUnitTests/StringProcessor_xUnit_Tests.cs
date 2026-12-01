using System;
using Moq;
using MyApp;
using Xunit;

namespace MyApp.xUnitTests
{
    public class StringProcessor_xUnit_Tests
    {
        [Fact]
        public void IsPalindrome_ValidPalindrome_LogsMessage()
        {
            // Arrange
            var mockLogger = new Mock<ILogger>();
            var sut = new StringProcessor(mockLogger.Object);

            // Act
            var result = sut.IsPalindrome("А роза упала на лапу Азора");

            // Assert
            Assert.True(result);
            mockLogger.Verify(l => l.Log("Palindrome detected"), Times.Once);
        }

        [Fact]
        public void IsPalindrome_NotPalindrome_DoesNotLog()
        {
            var mockLogger = new Mock<ILogger>();
            var sut = new StringProcessor(mockLogger.Object);

            var result = sut.IsPalindrome("привет");

            Assert.False(result);
            mockLogger.Verify(l => l.Log(It.IsAny<string>()), Times.Never);
        }

        [Theory]
        [InlineData("")]
        [InlineData("   ")]
        [InlineData(null)]
        public void IsPalindrome_EmptyInput_ReturnsFalse(string? input)
        {
            var mockLogger = new Mock<ILogger>();
            var sut = new StringProcessor(mockLogger.Object);

            var result = sut.IsPalindrome(input!);

            Assert.False(result);
        }

        [Fact]
        public void Constructor_NullLogger_Throws()
        {
            Assert.Throws<ArgumentNullException>(() => new StringProcessor(null!));
        }
    }
}
