namespace ProyectoEquipoNaranja.Services
{
    public class MapaMatrizService
    {
        private readonly char[,] _tablero;

        public MapaMatrizService(int filas, int columnas)
        {
            _tablero = new char[filas, columnas];
            InicializarTablero();
        }

        private void InicializarTablero()
        {
            for (int f = 0; f < _tablero.GetLength(0); f++)
            {
                for (int c = 0; c < _tablero.GetLength(1); c++)
                {
                    _tablero[f, c] = '.';
                }
            }
        }

        public void ColocarElemento(int fila, int columna, char simbolo)
        {
            if (fila >= 0 && fila < _tablero.GetLength(0) &&
                columna >= 0 && columna < _tablero.GetLength(1))
            {
                _tablero[fila, columna] = simbolo;
            }
        }
    }
}