import traitlets


def _clip(value):
    if value > 1.0:
        return 1.0
    elif value < -1.0:
        return -1.0
    else:
        return value


class Racecar(traitlets.HasTraits):
    steering = traitlets.Float()
    throttle = traitlets.Float()
    
    @traitlets.validate('steering')
    def _clip_steering(self, proposal):
        return _clip(proposal['value'])
        
    @traitlets.validate('throttle')
    def _clip_throttle(self, proposal):
        return _clip(proposal['value'])