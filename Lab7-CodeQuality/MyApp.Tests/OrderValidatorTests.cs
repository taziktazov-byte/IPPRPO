using Moq;
using Xunit;

namespace MyApp.Tests
{
    public class OrderValidatorTests
    {
        private readonly Mock<IOrderRepository> _repository = new();
        private readonly Mock<ILogger> _logger = new();

        private OrderValidator CreateSut() => new(_repository.Object, _logger.Object);

        [Fact]
        public void Validate_ValidOrder_ReturnsTrueAndLogsAccepted()
        {
            _repository.Setup(r => r.Exists(42)).Returns(false);

            var result = CreateSut().Validate(42, 1000m, 3);

            Assert.True(result);
            _logger.Verify(l => l.Log("Order accepted"), Times.Once);
        }

        [Fact]
        public void Validate_NoItems_ReturnsFalse()
        {
            var result = CreateSut().Validate(42, 1000m, 0);

            Assert.False(result);
            _logger.Verify(l => l.Log("Order rejected: no items"), Times.Once);
        }

        [Fact]
        public void Validate_NonPositiveTotal_ReturnsFalse()
        {
            var result = CreateSut().Validate(42, 0m, 2);

            Assert.False(result);
            _logger.Verify(l => l.Log("Order rejected: invalid total"), Times.Once);
        }

        [Fact]
        public void Validate_ExistingOrder_ReturnsFalse()
        {
            _repository.Setup(r => r.Exists(7)).Returns(true);

            var result = CreateSut().Validate(7, 500m, 1);

            Assert.False(result);
            _logger.Verify(l => l.Log("Order rejected: already exists"), Times.Once);
        }

        [Fact]
        public void Constructor_NullRepository_Throws()
        {
            Assert.Throws<ArgumentNullException>(
                () => new OrderValidator(null!, _logger.Object));
        }

        [Fact]
        public void Constructor_NullLogger_Throws()
        {
            Assert.Throws<ArgumentNullException>(
                () => new OrderValidator(_repository.Object, null!));
        }
    }
}
