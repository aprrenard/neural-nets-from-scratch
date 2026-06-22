class Value:
    def __init__(self, scalar, _children=[], _op='', _name=''):
        self.scalar = scalar
        self.grad = 0.0
        self._backward = lambda: None
        self._prev = _children
        self._op = _op
        self._name = _name

    def __repr__(self):
        return f"Value(scalar {self.scalar}, gradient {self.grad})"
    
    def __add__(self, other):
        out = Value(self.scalar + other.scalar, [self, other], '+', f'{self._name} + {other._name}')
    
        def _backward():
            self.grad += 1. * out.grad
            other.grad += 1. * out.grad
        out._backward = _backward

        return out
    
    def __mul__(self, other):
        out = Value(self.scalar * other.scalar, [self, other], '*')
    
        def _backward():
            self.grad += other.scalar * out.grad
            other.grad += self.scalar * out.grad
        out._backward = _backward
    
        return out

    def backward(self):

        topo = []
        seen = [] 
        def sorting(v):
            for child in v._prev:
                if child not in seen:
                    seen.append(child)
                    sorting(child)
            topo.append(v)
            return topo
        
        sorting(self)

        self.grad = 1
        for node in reversed(topo):
            node._backward()
