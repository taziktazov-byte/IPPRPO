using System;
using Moq;
using MyApp;
using NUnit.Framework;

namespace MyApp.NUnitTests
{
    [TestFixture]
    public class StringProcessor_NUnit_Tests
    {
        [Test]
        public void IsPalindrome_ValidPalindrome_LogsMessage()
        {
            // Arrange
            var mockLogger = new Mock<ILogger>();
            var sut = new StringProcessor(mockLogger.Object);

            // Act
            var result = sut.IsPalindrome("А роза упала на лапу Азора");

            // Assert
            Assert.That(result, Is.True);
            mockLogger.Verify(l => l.Log("Palindrome detected"), Times.Once);
        }

        [Test]
        public void IsPalindrome_NotPalindrome_DoesNotLog()
        {
            var mockLogger = new Mock<ILogger>();
            var sut = new StringProcessor(mockLogger.Object);

            var result = sut.IsPalindrome("привет");

            Assert.That(result, Is.False);
            mockLogger.Verify(l => l.Log(It.IsAny<string>()), Times.Never);
        }

        [TestCase("")]
        [TestCase("   ")]
        [TestCase(null)]
        public void IsPalindrome_EmptyInput_ReturnsFalse(string? input)
        {
            var mockLogger = new Mock<ILogger>();
            var sut = new StringProcessor(mockLogger.Object);

            Assert.That(sut.IsPalindrome(input!), Is.False);
        }

        [Test]
        public void Constructor_NullLogger_Throws()
        {
            Assert.Throws<ArgumentNullException>(() => new StringProcessor(null!));
        }
    }
}
