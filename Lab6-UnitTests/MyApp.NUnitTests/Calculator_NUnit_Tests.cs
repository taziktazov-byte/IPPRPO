using System;
using MyApp;
using NUnit.Framework;

namespace MyApp.NUnitTests
{
    [TestFixture]
    public class Calculator_NUnit_Tests
    {
        [Test]
        public void Add_ShouldReturnSum()
        {
            var sut = new Calculator();

            var result = sut.Add(4, 6);

            Assert.That(result, Is.EqualTo(10));
        }

        [Test]
        public void Divide_ByZero_ShouldThrow()
        {
            var sut = new Calculator();

            var ex = Assert.Throws<DivideByZeroException>(() => sut.Divide(5, 0));

            Assert.That(ex!.Message, Is.EqualTo("Cannot divide by zero."));
        }
    }
}
