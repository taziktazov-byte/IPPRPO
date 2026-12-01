using Xunit;

namespace MyApp.Tests
{
    public class PasswordStrengthCheckerTests
    {
        private readonly PasswordStrengthChecker _sut = new();

        [Theory]
        [InlineData(null)]
        [InlineData("")]
        [InlineData("Ab1")]              // короче минимальной длины
        [InlineData("abcdefgh")]         // только строчные
        [InlineData("abcdefg1")]         // нет заглавных
        public void Evaluate_WeakPasswords_ReturnsWeak(string? password)
        {
            Assert.Equal(PasswordStrength.Weak, _sut.Evaluate(password));
        }

        [Theory]
        [InlineData("Abcdefg1")]         // 8 символов, цифра + регистры
        [InlineData("Password1")]
        public void Evaluate_MediumPasswords_ReturnsMedium(string password)
        {
            Assert.Equal(PasswordStrength.Medium, _sut.Evaluate(password));
        }

        [Theory]
        [InlineData("Abcdefgh123!")]     // 12+ символов, все классы символов
        [InlineData("Str0ng!Passw0rd")]
        public void Evaluate_StrongPasswords_ReturnsStrong(string password)
        {
            Assert.Equal(PasswordStrength.Strong, _sut.Evaluate(password));
        }

        [Fact]
        public void IsAcceptable_StrongPassword_ReturnsTrue()
        {
            Assert.True(_sut.IsAcceptable("Str0ng!Passw0rd"));
        }

        [Fact]
        public void IsAcceptable_WeakPassword_ReturnsFalse()
        {
            Assert.False(_sut.IsAcceptable("weak"));
        }
    }
}
