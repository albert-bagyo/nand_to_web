class Simulator():

    def __init__( self, high_level_component ):
        self.hlc = high_level_component()

    def tick(self):
        self.hlc.eval()

    def tick_forever(self):
        while True:
            try:
                self.tick()
            
            except KeyboardInterrupt:
                print('Exiting gracefully')
                break
