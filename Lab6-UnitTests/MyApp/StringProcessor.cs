namespace MyApp
{
    /// <summary>
    /// Класс с зависимостью от <see cref="ILogger"/> — пример для тестирования с Moq.
    /// </summary>
    public class StringProcessor
    {
        private readonly ILogger _logger;

        public StringProcessor(ILogger logger)
        {
            _logger = logger ?? throw new ArgumentNullException(nameof(logger));
        }

        public bool IsPalindrome(string input)
        {
            if (string.IsNullOrWhiteSpace(input))
                return false;

            var cleaned = input.ToLower().Replace(" ", string.Empty);
            var reversed = new string(cleaned.Reverse().ToArray());

            bool result = cleaned == reversed;

            if (result)
                _logger.Log("Palindrome detected");

            return result;
        }
    }
}
