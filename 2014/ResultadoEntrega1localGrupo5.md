Funciona bien, y la implementación se entiende pero con un poco de
trabajo, igual que la parte de búsqueda tradicional, hay mucho código
super complejo innecesariamente. En clases puedo contarles más en
detalle.

Un detalle: en un lugar, hacen un random.choice de un sorted(\...), cosa
que no tiene mucho sentido (si lo van a tomar al azar, para qué
ordenarlo antes?).
