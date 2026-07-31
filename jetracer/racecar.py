import traitlets


class Racecar(traitlets.HasTraits):
    steering = traitlets.Float()
    throttle = traitlets.Float()
    
    @staticmethod
    def _clip(value):
        return max(-1.0, min(1.0, value))
    
    @traitlets.validate('steering')
    def _clip_steering(self, proposal):
        return self._clip(proposal['value'])
        
    @traitlets.validate('throttle')
    def _clip_throttle(self, proposal):
        return self._clip(proposal['value'])