namespace MyApp
{
    /// <summary>
    /// Конвертер температур. Класс используется в лабораторной работе №7
    /// как объект статического анализа (SonarQube / ReSharper).
    /// </summary>
    public class TemperatureConverter
    {
        /// <summary>Абсолютный ноль по шкале Цельсия.</summary>
        public const double AbsoluteZeroCelsius = -273.15;

        /// <summary>Коэффициент перевода: 9/5.</summary>
        private const double CelsiusToFahrenheitFactor = 9.0 / 5.0;

        /// <summary>Смещение шкалы Фаренгейта.</summary>
        private const double FahrenheitOffset = 32.0;

        /// <summary>
        /// Переводит температуру из градусов Цельсия в градусы Фаренгейта
        /// (F = C * 9/5 + 32).
        /// </summary>
        /// <param name="celsius">Температура в градусах Цельсия.</param>
        /// <returns>Температура в градусах Фаренгейта.</returns>
        /// <exception cref="ArgumentOutOfRangeException">
        /// Температура ниже абсолютного нуля.
        /// </exception>
        public double CelsiusToFahrenheit(double celsius)
        {
            if (double.IsNaN(celsius))
                throw new ArgumentException(
                    "Температура не может быть NaN.", nameof(celsius));

            if (celsius < AbsoluteZeroCelsius)
                throw new ArgumentOutOfRangeException(
                    nameof(celsius),
                    celsius,
                    "Температура не может быть ниже абсолютного нуля.");

            return (celsius * CelsiusToFahrenheitFactor) + FahrenheitOffset;
        }

        /// <summary>
        /// Переводит температуру из градусов Фаренгейта в градусы Цельсия
        /// (C = (F - 32) * 5/9).
        /// </summary>
        /// <param name="fahrenheit">Температура в градусах Фаренгейта.</param>
        /// <returns>Температура в градусах Цельсия.</returns>
        public double FahrenheitToCelsius(double fahrenheit)
        {
            if (double.IsNaN(fahrenheit))
                throw new ArgumentException(
                    "Температура не может быть NaN.", nameof(fahrenheit));

            return (fahrenheit - FahrenheitOffset) / CelsiusToFahrenheitFactor;
        }
    }
}
