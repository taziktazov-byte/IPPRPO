namespace MyApp
{
    /// <summary>
    /// Конвертер температур (вариант 2).
    /// </summary>
    public class TemperatureConverter
    {
        /// <summary>
        /// Абсолютный ноль по шкале Цельсия.
        /// </summary>
        public const double AbsoluteZeroCelsius = -273.15;

        /// <summary>
        /// Переводит температуру из градусов Цельсия в градусы Фаренгейта
        /// по формуле F = C * 9 / 5 + 32.
        /// </summary>
        /// <param name="celsius">Температура в градусах Цельсия.</param>
        /// <returns>Температура в градусах Фаренгейта.</returns>
        /// <exception cref="ArgumentOutOfRangeException">
        /// Если температура ниже абсолютного нуля (-273.15 °C).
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
                    "Температура не может быть ниже абсолютного нуля (-273.15 °C).");

            return (celsius * 9.0 / 5.0) + 32.0;
        }

        /// <summary>
        /// Обратное преобразование: градусы Фаренгейта в градусы Цельсия.
        /// </summary>
        public double FahrenheitToCelsius(double fahrenheit)
        {
            if (double.IsNaN(fahrenheit))
                throw new ArgumentException(
                    "Температура не может быть NaN.", nameof(fahrenheit));

            return (fahrenheit - 32.0) * 5.0 / 9.0;
        }
    }
}
