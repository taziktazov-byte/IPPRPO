using Xunit;

namespace MyApp.Tests
{
    public class StatisticsServiceTests
    {
        private readonly StatisticsService _sut = new();

        [Fact]
        public void Average_OddCount_ReturnsMean()
        {
            Assert.Equal(2.0, _sut.Average(new[] { 1.0, 2.0, 3.0 }), 10);
        }

        [Fact]
        public void Average_EvenCount_ReturnsMean()
        {
            Assert.Equal(2.5, _sut.Average(new[] { 1.0, 2.0, 3.0, 4.0 }), 10);
        }

        [Fact]
        public void Average_EmptyCollection_Throws()
        {
            Assert.Throws<ArgumentException>(() => _sut.Average(Array.Empty<double>()));
        }

        [Fact]
        public void Average_Null_Throws()
        {
            Assert.Throws<ArgumentNullException>(() => _sut.Average(null!));
        }

        [Fact]
        public void Median_OddCount_ReturnsMiddle()
        {
            Assert.Equal(2.0, _sut.Median(new[] { 3.0, 1.0, 2.0 }), 10);
        }

        [Fact]
        public void Median_EvenCount_ReturnsAverageOfMiddle()
        {
            Assert.Equal(2.5, _sut.Median(new[] { 4.0, 1.0, 3.0, 2.0 }), 10);
        }

        [Fact]
        public void Median_EmptyCollection_Throws()
        {
            Assert.Throws<ArgumentException>(() => _sut.Median(Array.Empty<double>()));
        }

        [Fact]
        public void Median_Null_Throws()
        {
            Assert.Throws<ArgumentNullException>(() => _sut.Median(null!));
        }

        [Fact]
        public void Variance_KnownSet_ReturnsExpected()
        {
            // Выборочная дисперсия для {1,2,3,4,5}: 2.5
            Assert.Equal(2.5, _sut.Variance(new[] { 1.0, 2.0, 3.0, 4.0, 5.0 }), 10);
        }

        [Fact]
        public void Variance_SingleElement_ReturnsZero()
        {
            Assert.Equal(0.0, _sut.Variance(new[] { 42.0 }), 10);
        }

        [Fact]
        public void Variance_EmptyCollection_Throws()
        {
            Assert.Throws<ArgumentException>(
                () => _sut.Variance(Array.Empty<double>()));
        }

        [Fact]
        public void Variance_Null_Throws()
        {
            Assert.Throws<ArgumentNullException>(() => _sut.Variance(null!));
        }

        [Fact]
        public void Max_KnownSet_ReturnsMaximum()
        {
            Assert.Equal(9.0, _sut.Max(new[] { 1.0, 9.0, 4.0 }), 10);
        }

        [Fact]
        public void Max_EmptyCollection_Throws()
        {
            Assert.Throws<ArgumentException>(() => _sut.Max(Array.Empty<double>()));
        }

        [Fact]
        public void Max_Null_Throws()
        {
            Assert.Throws<ArgumentNullException>(() => _sut.Max(null!));
        }
    }
}
