namespace MyApp
{
    /// <summary>
    /// Внешняя зависимость, которую в тестах подменяем мок-объектом (Moq).
    /// </summary>
    public interface ILogger
    {
        void Log(string message);
    }
}
