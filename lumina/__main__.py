from lumina.simulator import ConsciousnessSimulator, NeuralSignature

sim = ConsciousnessSimulator()
field = sim.initialize_neural_field(dimensions=128)

human = NeuralSignature(frequency=40.0, amplitude=1.2, phase_offset=0.5, coherence=0.91)
ai = NeuralSignature(frequency=41.2, amplitude=1.1, phase_offset=0.48, coherence=0.95)

result = sim.attempt_symbiosis(human, ai)
