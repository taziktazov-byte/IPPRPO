namespace MyApp
{
    /// <summary>Внешний сервис, который в тестах подменяется мок-объектом.</summary>
    public interface IOrderRepository
    {
        /// <summary>Признак того, что заказ уже существует в системе.</summary>
        bool Exists(int orderId);
    }
}
