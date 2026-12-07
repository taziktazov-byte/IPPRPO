namespace MyApp
{
    /// <summary>
    /// Вычисление базовых статистик набора данных.
    /// Намеренно содержит развилки для проверки покрытия кода тестами.
    /// </summary>
    public class StatisticsService
    {
        /// <summary>Среднее арифметическое. Пустой набор недопустим.</summary>
        public double Average(IReadOnlyCollection<double> values)
        {
            ArgumentNullException.ThrowIfNull(values);

            if (values.Count == 0)
                throw new ArgumentException(
                    "Набор данных не может быть пустым.", nameof(values));

            double sum = 0;
            foreach (var value in values)
                sum += value;

            return sum / values.Count;
        }

        /// <summary>
        /// Медиана. Для чётного количества элементов — среднее двух центральных.
        /// </summary>
        public double Median(IReadOnlyCollection<double> values)
        {
            ArgumentNullException.ThrowIfNull(values);

            if (values.Count == 0)
                throw new ArgumentException(
                    "Набор данных не может быть пустым.", nameof(values));

            var sorted = values.OrderBy(v => v).ToArray();
            int middle = sorted.Length / 2;

            if (sorted.Length % 2 == 0)
                return (sorted[middle - 1] + sorted[middle]) / 2.0;

            return sorted[middle];
        }

        /// <summary>
        /// Выборочная дисперсия (делитель n − 1); для одного элемента возвращает 0.
        /// </summary>
        public double Variance(IReadOnlyCollection<double> values)
        {
            ArgumentNullException.ThrowIfNull(values);

            if (values.Count == 0)
                throw new ArgumentException(
                    "Набор данных не может быть пустым.", nameof(values));

            if (values.Count == 1)
                return 0;

            double mean = Average(values);
            double sumOfSquares = values.Sum(v => (v - mean) * (v - mean));

            return sumOfSquares / (values.Count - 1);
        }

        /// <summary>Максимальное значение набора.</summary>
        public double Max(IReadOnlyCollection<double> values)
        {
            ArgumentNullException.ThrowIfNull(values);

            if (values.Count == 0)
                throw new ArgumentException(
                    "Набор данных не может быть пустым.", nameof(values));

            return values.Max();
        }
    }
}
