namespace MyApp
{
    /// <summary>
    /// Проверяет корректность заказа: сумма больше нуля, есть товары,
    /// заказ ещё не зарегистрирован во внешнем сервисе.
    /// </summary>
    public class OrderValidator
    {
        private readonly IOrderRepository _repository;
        private readonly ILogger _logger;

        public OrderValidator(IOrderRepository repository, ILogger logger)
        {
            _repository = repository
                ?? throw new ArgumentNullException(nameof(repository));
            _logger = logger
                ?? throw new ArgumentNullException(nameof(logger));
        }

        /// <summary>Проверяет заказ и пишет причину отказа в лог.</summary>
        /// <param name="orderId">Идентификатор заказа.</param>
        /// <param name="total">Сумма заказа.</param>
        /// <param name="itemsCount">Количество товаров.</param>
        public bool Validate(int orderId, decimal total, int itemsCount)
        {
            if (itemsCount <= 0)
            {
                _logger.Log("Order rejected: no items");
                return false;
            }

            if (total <= 0)
            {
                _logger.Log("Order rejected: invalid total");
                return false;
            }

            if (_repository.Exists(orderId))
            {
                _logger.Log("Order rejected: already exists");
                return false;
            }

            _logger.Log("Order accepted");
            return true;
        }
    }
}
