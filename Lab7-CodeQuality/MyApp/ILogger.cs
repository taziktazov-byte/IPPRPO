namespace MyApp
{
    /// <summary>Простой логгер — зависимость, удобная для моков.</summary>
    public interface ILogger
    {
        void Log(string message);
    }
}
