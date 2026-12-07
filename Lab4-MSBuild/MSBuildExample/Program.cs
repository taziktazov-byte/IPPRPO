using System;

namespace MSBuildExample
{
    /// <summary>
    /// Демонстрационное приложение для лабораторной работы №4 (вариант 2).
    /// Показывает, в какой конфигурации была выполнена сборка.
    /// </summary>
    public static class Program
    {
        public static void Main()
        {
            Console.WriteLine("MSBuildExample запущен.");
            Console.WriteLine($"Конфигурация: {GetConfiguration()}");
            Console.WriteLine(
                "Сообщение о конфигурации печатает таргет ShowConfigurationMessage "
                + "во время сборки.");
        }

        /// <summary>
        /// Возвращает конфигурацию, с которой был собран проект.
        /// Символы DEBUG_BUILD / RELEASE_BUILD задаются в .csproj
        /// через DefineConstants.
        /// </summary>
        public static string GetConfiguration()
        {
#if DEBUG_BUILD
            return "Debug";
#elif RELEASE_BUILD
            return "Release";
#else
            return "Unknown";
#endif
        }
    }
}
