namespace MyApp
{
    /// <summary>Оценка надёжности пароля.</summary>
    public enum PasswordStrength
    {
        Weak = 0,
        Medium = 1,
        Strong = 2
    }

    /// <summary>
    /// Проверяет пароль на длину, наличие цифр, заглавных и строчных букв.
    /// </summary>
    public class PasswordStrengthChecker
    {
        public const int MinimalLength = 8;
        public const int StrongLength = 12;

        /// <summary>Возвращает оценку надёжности пароля.</summary>
        public PasswordStrength Evaluate(string? password)
        {
            if (string.IsNullOrEmpty(password) || password.Length < MinimalLength)
                return PasswordStrength.Weak;

            bool hasDigit = password.Any(char.IsDigit);
            bool hasUpper = password.Any(char.IsUpper);
            bool hasLower = password.Any(char.IsLower);
            bool hasSpecial = password.Any(c => !char.IsLetterOrDigit(c));

            if (password.Length >= StrongLength
                && hasDigit && hasUpper && hasLower && hasSpecial)
                return PasswordStrength.Strong;

            if (hasDigit && hasUpper && hasLower)
                return PasswordStrength.Medium;

            return PasswordStrength.Weak;
        }

        /// <summary>
        /// Проверяет, что пароль соответствует хотя бы среднему уровню.
        /// </summary>
        public bool IsAcceptable(string? password)
            => Evaluate(password) != PasswordStrength.Weak;
    }
}
