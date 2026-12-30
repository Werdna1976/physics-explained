/* The whole site's directory, in one place. Add a line here and every menu updates.
   # number | slug | part title | cover image | color | one-line pitch
   ## number | chapter title | picture | one-line teaser
   - page title | tags (b block, o open, u untested, x ruled out) | link if built (no link = shown as planned)
   . kind | name | one-sentence explanation | formula (optional)
   kinds: L law, I idea, E effect, X experiment, Q equation, O object, P particle, C constant, T theory */
window.DIRECTORY_TEXT = String.raw`
# 1 | motion | Motion and gravity | cradle | #d9431c | Why things move, stop, spin, fall, and orbit.
## 1.1 | Before Newton | galileo | Two thousand years of sensible wrong answers, and the ramp that ended them.
- Why Aristotle seemed right | x | before/index.html
. T | Natural motion | The old idea that things move only while pushed, and heavy things fall faster. It matches daily life because friction hides the truth.
- Galileo's ramps |  | before/ramps.html
. L | Law of falling bodies | Without air, everything falls the same way, and the distance grows with the square of the time. | d = ½ g t²
. X | Hammer and feather on the Moon | In 1971 Apollo 15 astronaut David Scott dropped both. They landed together.
. C | Acceleration of gravity, g | Near the ground, falling adds about 9.8 meters per second of speed every second. | g ≈ 9.8 m/s²
- You can't feel steady motion |  | before/steady.html
. I | Galilean relativity | Below deck on a smooth ship, no experiment tells you whether you're moving.
. I | Reference frame | The point of view you measure from. Most arguments about motion are really about this.
## 1.2 | Newton's laws | shove | An astronaut shoves a couch. The cat is not consulted. Plus a boat, a falling mouse, and the calculus you already know.
- Speed, velocity, and vectors | b | newton/velocity.html
. I | Vector | A quantity with a size and a direction, drawn as an arrow. Arrows add tip to tail.
. I | Velocity | Speed plus direction. Turning a corner at a steady speed still changes your velocity.
- Rates of change: calculus in pictures | b | newton/calculus.html
. I | Derivative | How fast something is changing right now: the steepness of its graph. | v = dx/dt
. I | Integral | Adding up many tiny pieces to get a total: the area under a graph. | x = ∫ v dt
- Force and acceleration | | newton/index.html
. L | Newton's first law | Things keep doing what they're doing, still or moving straight, unless a net force acts on them. | F = 0 → v stays the same
. L | Newton's second law | Push harder and it accelerates more. Give it more mass and it accelerates less. | F = m a
. I | Inertia | How stubbornly something resists a change in its motion. Mass measures it.
. I | Mass and weight | Mass is how much stuff there is. Weight is gravity's pull on it, so it changes on the Moon. | W = m g
- Action and reaction | | newton/action-reaction.html
. L | Newton's third law | Forces come in pairs. Push on a wall and it pushes back on you equally hard. | F₁₂ = −F₂₁
. I | Normal force | The push a surface gives back. It's what a bathroom scale reads.
- Friction and drag | | newton/friction.html
. I | Static and kinetic friction | Getting a couch moving is harder than keeping it moving. | f ≤ μ N
. E | Terminal velocity | The speed at which air drag balances weight, so a falling skydiver stops speeding up.
. L | Hooke's law | Stretch a spring twice as far and it pulls back twice as hard. | F = −k x
## 1.3 | Momentum | cradle | Drop an egg, crash some bumper cars, and find out what a desk toy knows about algebra.
- What momentum is | | momentum/index.html
. I | Momentum | Mass times velocity: how hard something is to stop. | p = m v
. I | Impulse | A force applied over time changes momentum. Airbags stretch the time to shrink the force. | F Δt = Δp
- Head-on collisions | | momentum/collisions.html
. L | Conservation of momentum | With no outside push, the total momentum never changes, whatever crashes into what. | Σp before = Σp after
. O | Newton's cradle | Lift one ball and one flies out the far side. Momentum and energy together allow almost nothing else.
. I | Elastic and inelastic collisions | Bouncy collisions keep the motion energy. Sticky ones turn some of it into heat and dents.
- Pool-table collisions | | momentum/pool.html
. I | Center of mass | The balance point. A thrown wrench tumbles, but this point flies in a smooth arc.
- Rockets | | momentum/rockets.html
. Q | Rocket equation | Speed gained depends on exhaust speed and the ratio of full to empty mass, which is why rockets are mostly fuel. | Δv = vₑ ln(m₀/m₁)
## 1.4 | Spin | spin | A swivel chair, two dumbbells, a seesaw with an elephant on it, and a wheel that refuses to fall.
- Levers and torque | | spin/index.html
. I | Torque | Twisting force: push times distance from the hinge. That's why door handles are far from the hinges. | τ = r F
. L | Law of the lever | A small push far out balances a big one close in. | F₁ d₁ = F₂ d₂
- The spinning skater | | spin/skater.html
. L | Conservation of angular momentum | Pull your arms in and you spin faster, because total spin has to stay the same. | L = I ω
. I | Moment of inertia | Resistance to spinning up. It depends on how far the mass sits from the axis. | I = Σ m r²
. E | Centrifugal and Coriolis effects | Pushes that appear only because your viewpoint is rotating. They steer hurricanes.
- The gyroscope that won't fall | | spin/gyroscope.html
. E | Precession | A tilted spinning top circles slowly where a still one would topple.
## 1.5 | Gravity and orbits | orbit | Put a cannonball in orbit, break the Moon into a ring, and start three stars that never do the same thing twice.
- The apple and the Moon |  | gravity/index.html
. L | Newton's law of gravity | Everything pulls on everything. Double the distance and the pull drops to a quarter. | F = G m₁m₂ / r²
. C | Gravitational constant, G | The number that sets gravity's strength. Cavendish's 1798 experiment made it measurable. | G ≈ 6.67 × 10⁻¹¹
- Newton's cannonball |  | gravity/cannonball.html
. I | Orbit | Falling around the Earth: moving sideways fast enough that the ground curves away beneath you.
. I | Escape velocity | The launch speed needed to coast away for good. For Earth it's about 11.2 km/s. | v = √(2GM/r)
. E | Weightlessness | Astronauts float because they're falling together with their ship. Gravity up there is still strong.
- Kepler's ellipses |  | gravity/kepler.html
. L | Kepler's first law | Planets move in ellipses with the Sun at one focus.
. L | Kepler's second law | A planet sweeps out equal areas in equal times, so it moves faster when closer in.
. L | Kepler's third law | Bigger orbits take longer, in a strict pattern. | T² ∝ a³
- Tides |  | gravity/tides.html
. E | Tidal force | The Moon pulls the near side of Earth harder than the far side, stretching the oceans both ways.
- Three bodies and chaos |  | gravity/chaos.html
. I | Three-body problem | Two orbiting bodies are easy. Add a third and there's no general tidy formula.
. I | Chaos | Tiny differences at the start grow until prediction fails, even though every rule is exact.
. O | Lagrange points | Five spots where a small object can keep pace with two larger ones. The Webb telescope orbits near one.
## 1.6 | Deeper laws | wave | How high a candy bar can lift an elephant, and the idea many physicists call the most beautiful of all.
- Energy and work |  | laws/index.html
. L | Conservation of energy | Energy changes form but never disappears. | E total = constant
. I | Kinetic energy | Energy of motion. Double the speed and you get four times as much. | K = ½ m v²
. I | Potential energy | Energy stored by position, like a rock on a ledge. | U = m g h
. I | Work and power | Work is force through a distance. Power is how quickly it's done. | W = F d,  P = W/t
- Pendulums and springs |  | laws/pendulum.html
. E | Simple harmonic motion | The rhythm of anything pulled back in proportion to how far it has moved. | T = 2π√(L/g)
. E | Resonance | Push a swing in time with its own rhythm and small pushes add up.
- Least action | b | laws/least-action.html
. L | Principle of least action | Of all the paths something could take, nature picks one that balances a single quantity called the action. | δS = 0
- Why symmetry means something is conserved | b | laws/symmetry.html
. L | Noether's theorem | Every smooth symmetry comes with a conserved quantity. Laws that don't change over time give you energy conservation.

# 2 | heat | Heat and chance | gas | #c97a00 | Trillions of tiny collisions, and why time seems to run one way.
## 2.1 | Engines | gas | Boil water with a horse, drive the best engine nature allows, and work a shift at the perpetual motion desk of the patent office.
- Heat is not temperature |  | heat/index.html
. I | Temperature | A measure of how energetically particles jiggle on average.
. I | Heat | Energy on the move from hot to cold.
. L | Zeroth law of thermodynamics | If two things each match a thermometer, they match each other. That's why thermometers work.
. L | First law of thermodynamics | Heat added goes into internal energy or work. You can't get out more than you put in. | ΔU = Q − W
. I | Conduction, convection, radiation | The three ways heat travels: by touch, by flow, and by light.
. I | Latent heat | Melting ice soaks up heat without getting warmer.
- Heat as a fluid | x | heat/caloric.html
. T | Caloric | The abandoned idea that heat is an invisible fluid. Rumford noticed that boring cannons made endless amounts of it.
- The best possible engine |  | heat/engine.html
. L | Carnot limit | No engine can beat an efficiency set by its hot and cold temperatures. | η ≤ 1 − T cold / T hot
- Perpetual motion | x | heat/perpetual.html
. I | Perpetual motion machines | Every design breaks the first law, the second law, or both.
## 2.2 | Atoms and odds | coins | Flip a thousand coins, meet a crowd that never stops shoving, and catch atoms in the act.
- Probability | b | heat/odds.html
. I | Law of large numbers | One coin flip is a mystery. A million flips are nearly certain to come out close to half heads.
. I | Bell curve | Add up many small random effects and this shape appears.
- A gas is a crowd of particles |  | heat/gas.html
. L | Ideal gas law | Squeeze a gas or heat it and the pressure rises. | P V = n R T
. L | Boyle's law | At a steady temperature, half the volume means twice the pressure. | P V = constant
. L | Charles's law | At a steady pressure, a hotter gas takes up more room. | V / T = constant
. Q | Maxwell–Boltzmann distribution | How particle speeds spread out in a gas: most in the middle, a few very fast.
- Brownian motion: seeing atoms at work |  | heat/brownian.html
. E | Brownian motion | Pollen specks jitter because unseen molecules hit them. Einstein's 1905 analysis helped prove atoms are real.
. C | Avogadro's number | The number of particles in a mole. | 6.022 × 10²³
## 2.3 | Entropy | mix | Why shelves don't tidy themselves, a demon who nearly broke physics, and the biggest open question about yesterday.
- Counting arrangements |  | heat/entropy.html
. I | Entropy | A count of how many hidden arrangements look the same from outside. Messy has far more than tidy. | S = k ln W
. C | Boltzmann constant | The exchange rate between temperature and energy. | k = 1.380649 × 10⁻²³ J/K
- The second law |  | heat/second-law.html
. L | Second law of thermodynamics | Total entropy in an isolated system doesn't go down. Eggs scramble but don't unscramble. | ΔS ≥ 0
. L | Third law of thermodynamics | You can approach absolute zero but never reach it in a finite number of steps.
. C | Absolute zero | The coldest possible temperature. | 0 K = −273.15 °C
- Maxwell's demon |  | heat/demon.html
. I | Maxwell's demon | A tiny doorman sorting fast molecules from slow ones seems to beat the second law, until you count the cost of its memory.
. L | Landauer's principle | Erasing one bit of information must give off a minimum amount of heat. | E ≥ k T ln 2
- Why does time have a direction? | o | heat/arrow.html
. I | Arrow of time | The basic laws barely care which way time runs. The one-way feel traces back to a very orderly early universe, which nobody has explained.

# 3 | light | Light and fields | prism | #0d7a6c | What light is, and how electricity and magnetism turned out to be one thing.
## 3.1 | Waves | siren | An ice cream truck breaks the sound barrier, headphones make silence out of noise, and sand on a plate draws doilies for Napoleon.
- What a wave is | b | light/index.html
. I | Wavelength, frequency, speed | Longer waves arrive less often. Multiply the two to get the speed. | v = f λ
. I | Wave equation | One rule that describes strings, sound, and light: the curvier a spot is, the harder it's pulled back.
- When waves meet | b | light/interference.html
. E | Interference | Two waves can add up or cancel out. Noise-canceling headphones use the second one.
. E | Diffraction | Waves spread out after squeezing through a gap, more so when the gap is small.
. I | Fourier analysis | Any wiggle can be built from plain waves added together.
- Sound and the Doppler effect |  | light/sound.html
. E | Doppler effect | A siren sounds higher coming toward you and lower going away.
. E | Sonic boom | Outrun your own sound and it piles up into one sharp crack.
- Standing waves |  | light/standing.html
. E | Harmonics | Only waves that fit the string survive. That's where musical notes come from. | f = n v / 2L
## 3.2 | How light behaves | spot | A mirror half your height, a hidden fish, three filters that beat two, and the bright spot that shouldn't have existed.
- Reflection and bending |  | light/refraction.html
. L | Law of reflection | Light bounces off a mirror at the same angle it arrived.
. L | Snell's law | Light bends when it changes speed between materials. | n₁ sin θ₁ = n₂ sin θ₂
. L | Fermat's principle | Light takes a path whose travel time can't be shortened by a small nudge, usually the fastest one.
. E | Total internal reflection | At a shallow angle light can't get out of glass, so it can be piped through optical fiber.
- Color |  | light/color.html
. I | Electromagnetic spectrum | Radio, microwaves, visible light, and X-rays are all one thing at different wavelengths.
. E | Dispersion | Glass bends blue more than red, so prisms make rainbows.
. E | Rayleigh scattering | Air scatters blue light more than red. That gives you blue skies and red sunsets.
- Polarization |  | light/polarization.html
. I | Polarization | The direction in which a light wave wiggles. Some sunglasses block one direction to cut glare.
. L | Malus's law | How much light gets through two tilted polarizers. | I = I₀ cos² θ
- Particle or wave? Newton to Young |  | light/particle-or-wave.html
. X | Young's interference experiment | Light plus light can make darkness. The full story is in the double slit chapter.
## 3.3 | Electricity and magnetism | ring | Shock a line of monks, build a motor, run a power plant, and shake a charge until it shines.
- Charge and the idea of a field | b | fields/index.html
. L | Coulomb's law | Opposite charges attract and like charges repel, weakening with the square of distance. | F = k q₁q₂ / r²
. I | Electric field | A map of the push a charge would feel at every point in space.
. L | Gauss's law | Field lines start and end on charges. Count the lines leaving a box and you know what's inside. | ∇·E = ρ/ε₀
- Currents and magnets |  | fields/currents.html
. L | Ohm's law | More voltage pushes more current. More resistance allows less. | V = I R
. L | Kirchhoff's laws | At a junction, current in equals current out. Around a loop, voltages add to zero.
. L | Ampère's law | Electric currents make magnetic fields that circle around them.
. I | Lorentz force | Magnets push moving charges sideways. That's how motors turn. | F = q(E + v × B)
. L | Gauss's law for magnetism | Cut a magnet in half and you get two magnets. No one has found a lone north pole. | ∇·B = 0
- Faraday's discovery |  | fields/faraday.html
. L | Faraday's law of induction | A changing magnetic field makes electricity. Most power plants depend on it. | ∇×E = −∂B/∂t
. L | Lenz's law | The induced current always fights the change that made it.
- Maxwell: light is a wave of fields |  | fields/maxwell.html
. Q | Maxwell's equations | Four rules that cover electricity, magnetism, and light.
. C | Speed of light, c | Maxwell's equations predicted this speed before anyone tied light to electricity. | c = 299,792,458 m/s
## 3.4 | The missing aether | jelly | Design a jelly that planets can fly through, race two swimmers, and hear black holes collide.
- The aether | x | aether/index.html
. T | Luminiferous aether | The invisible stuff light was supposed to ripple through. It isn't there.
- The experiment that found nothing |  | aether/michelson.html
. X | Michelson–Morley experiment | In 1887 it looked for Earth's motion through the aether and found none.

# 4 | relativity | Relativity | curved | #2050c0 | Time runs at different speeds, and gravity is the shape of space and time.
## 4.1 | The trouble with light | bolts | Chase a beam you can't gain on, get struck by lightning twice (or once, then again), and build the simplest clock there is.
- Everyone measures the same speed |  | relativity/index.html
. L | Constancy of the speed of light | Chase a light beam as fast as you like. It still leaves you at full speed.
. L | Principle of relativity | The laws of physics are the same for everyone moving steadily.
- "Now" depends on who's asking |  | relativity/now.html
. E | Relativity of simultaneity | Two events at the same time for you can happen in order for someone moving past.
- The light clock |  | relativity/light-clock.html
. I | Light clock | A clock made of bouncing light. Set it moving and the light has farther to go per tick.
## 4.2 | Rebuilding space and time | barn | Fit a 20-foot pole in a 12-foot barn, stack walkways at half the speed of light, and light a city with a paper clip.
- Moving clocks run slow |  | relativity/slow-clocks.html
. E | Time dilation | A clock moving past you ticks slower than yours. | Δt = γ Δτ
. Q | Lorentz factor, γ | The number that says how strong relativity's effects are at a given speed. | γ = 1/√(1 − v²/c²)
. I | Proper time | The time on a clock that makes the trip itself.
- Moving lengths shrink |  | relativity/lengths.html
. E | Length contraction | A fast ship measures short, along its direction of motion only. | L = L₀/γ
- Adding speeds near light |  | relativity/adding.html
. Q | Velocity addition | Half of light speed plus half of light speed makes 80%, not 100%. | w = (u+v)/(1+uv/c²)
. E | Relativistic Doppler effect | Light from something approaching looks bluer. From something leaving, it looks redder.
- Spacetime diagrams | b | relativity/diagrams.html
. I | Spacetime | Space and time as one thing, drawn with time going up and distance across.
. I | Light cone | Everything you could ever affect, and everything that could have affected you.
. I | Spacetime interval | The one separation that all observers agree on. | s² = (ct)² − x²
. Q | Lorentz transformation | The recipe for converting one traveler's times and distances into another's.
- The pole and the barn |  | relativity/barn.html
. I | Ladder paradox | Does a long pole fit in a short barn? Both answers are right, because "now" differs.
- E = mc² |  | relativity/emc2.html
. Q | Mass–energy equivalence | Mass is a very concentrated form of energy. | E = m c²
. Q | Energy–momentum relation | The full version, which also works for light. | E² = (pc)² + (mc²)²
## 4.3 | Deep dive: the twin paradox | hero-poster | One twin flies to a star and back. The other stays home, and gets a much longer beard. Both clocks are right.
- The big picture | | twin-paradox/index.html
. I | Twin paradox | One twin travels fast and comes home younger. It isn't a contradiction, and it has been tested.
. I | Worldline | Your path through spacetime. Its length is the time you live through.
- The playground | | twin-paradox/playground.html
. X | Flash-counting test | Each twin sends a yearly flash. Counting them settles who aged less.
. E | Constant 1 g space travel | Hold a comfortable push and the crew could cross enormous distances in one lifetime.
- The confusing parts | | twin-paradox/deep-dive.html
. I | Clock hypothesis | A good clock's rate depends on its speed, not on how hard it's being accelerated.
. E | Twin paradox without acceleration | Relay the time between passing ships and the gap is still there.
- Real twins, and why it matters | | twin-paradox/real-world.html
. X | Hafele–Keating experiment | In 1971, atomic clocks flown around the world came back disagreeing with the ones left at home, about as predicted.
. X | Muon storage ring | Muons racing around a ring at CERN lived about 29 times longer than muons at rest.
. X | Mountain muons | Particles that should decay on the way down reach sea level because their clocks run slow.
## 4.4 | Gravity as geometry | ants | Fall off a roof with an elevator, race two ants to the pole, set clocks up and down the stairs, and find the planet that never was.
- Falling feels like floating |  | relativity/falling.html
. L | Equivalence principle | In a closed box, you can't tell gravity from being accelerated.
. I | Geodesic | The straightest possible path through curved spacetime. Falling things follow one.
- Curved geometry | b | relativity/curved.html
. I | Curvature | On a globe, a triangle's angles add to more than 180 degrees.
. I | Metric tensor | The ruler that tells you distances and times at each point in curved spacetime. | ds² = gμν dxμ dxν
- Gravity slows time |  | relativity/gravity-time.html
. E | Gravitational time dilation | Clocks lower down run slower. Your feet are aging slightly less than your head.
. X | Pound–Rebka experiment | In 1960 it measured gravity's effect on light over the height of a tower.
. Q | Einstein field equations | Matter tells spacetime how to curve, and curved spacetime tells matter how to move. | Gμν + Λgμν = (8πG/c⁴) Tμν
- Bending light |  | relativity/bending.html
. X | 1919 eclipse expedition | Starlight passing the Sun shifted about as Einstein predicted.
. E | Gravitational lensing | A galaxy can act as a lens and show you several copies of whatever is behind it.
- Mercury's odd orbit |  | relativity/mercury.html
. E | Perihelion precession | Mercury's orbit turns by an extra 43 arcseconds a century. Einstein's theory explained it.
. E | Frame dragging | A spinning mass drags spacetime around with it, very slightly.
## 4.5 | Extremes | hole | Fly around a black hole, fall into one, hear two of them collide, and try to prop open a wormhole.
- Black holes |  | relativity/black-holes.html
. O | Black hole | A region where gravity is so strong that light can't leave.
. Q | Schwarzschild radius | The size at which a mass becomes a black hole. For Earth, about 9 millimeters. | r = 2GM/c²
. I | Event horizon | The point of no return. It isn't a surface, and you might not notice crossing it.
- Falling into one |  | relativity/falling-in.html
. E | Spaghettification | Your feet are pulled harder than your head, until it matters a great deal.
. I | Singularity | Where the equations predict infinite density, which probably means the theory has run out.
- Gravitational waves |  | relativity/waves.html
. E | Gravitational waves | Ripples in spacetime from violent events, first detected directly in 2015 by LIGO.
- Wormholes and time travel | u | relativity/wormholes.html
. O | Wormhole | A shortcut allowed by the equations. It would need exotic material that nobody has.
. I | Closed timelike curve | A path that loops back into its own past. Possible on paper, with no sign of it in nature.

# 5 | quantum | Quantum | slits | #92307d | The rules of the very small, which work perfectly and make no everyday sense.
## 5.1 | The first cracks | poker | A poker in the fire, a guess that embarrassed the man who made it, and a color that can knock electrons loose.
- Glowing objects and Planck's guess | | quantum/index.html
. E | Blackbody radiation | Hot things glow, and the old theory said they should glow infinitely in the ultraviolet.
. C | Planck constant, h | The size of nature's smallest step. | h = 6.62607015 × 10⁻³⁴ J·s
. L | Planck's law | Energy comes in packets sized by the light's frequency. | E = h f
. L | Wien's law | Hotter objects glow bluer. | λ max = b / T
. L | Stefan–Boltzmann law | Double the temperature and an object radiates 16 times the power. | P = σ A T⁴
- Light knocks electrons loose | | quantum/photoelectric.html
. E | Photoelectric effect | Dim blue light can free electrons when bright red light can't. This won Einstein his Nobel Prize. | K = h f − φ
. P | Photon | A single packet of light.
. E | Compton scattering | X-rays bounce off electrons like billiard balls.
- Bohr's atom, right for the wrong reasons | | quantum/bohr.html
. T | Bohr model | Electrons on fixed orbits. It gets hydrogen's colors right, but the orbits aren't real.
. E | Spectral lines | Each element glows in its own set of exact colors, like a barcode.
- Matter has a wavelength | | quantum/matter-waves.html
. Q | De Broglie wavelength | Everything has a wavelength. Yours is far too small to notice. | λ = h / p
## 5.2 | The rules | catbox | Waves that carry odds, a ball that walks through a wall, and a cat that was meant as an insult.
- Complex numbers as rotating arrows | b | quantum/arrows.html
. I | Complex number | A number with a size and an angle. Multiplying means rotating. | e^{iθ} = cos θ + i sin θ
- The wavefunction and its odds |  | quantum/wavefunction.html
. Q | Schrödinger equation | How a quantum state changes with time. | iħ ∂ψ/∂t = Ĥψ
. L | Born rule | Square the wave's size to get the odds. | P = |ψ|²
. I | Superposition | A quantum state can be a blend of possibilities that would normally exclude each other.
- Uncertainty | | quantum/uncertainty.html
. L | Heisenberg uncertainty principle | The better defined a particle's position is, the less defined its momentum. It isn't just clumsy measuring. | Δx Δp ≥ ħ/2
- Tunneling | | quantum/tunneling.html
. E | Quantum tunneling | Particles can turn up beyond walls they don't have the energy to climb. The Sun needs this to shine.
- Spin | | quantum/spin.html
. X | Stern–Gerlach experiment | In 1922, silver atoms split into exactly two beams instead of a smear.
. L | Pauli exclusion principle | No two electrons can share the same state. It's why matter takes up room.
. I | Fermions and bosons | Loners and joiners: matter particles refuse to share a state, while photons love to.
- Schrödinger's cat | | quantum/cat.html
. I | Schrödinger's cat | A joke about a cat, meant to show how strange superposition gets when scaled up.
. E | Decoherence | Contact with the surroundings washes out quantum blends quickly, which is why you never see the cat blurred.
. E | Quantum Zeno effect | Check a quantum system often enough and it can't change. A watched pot.
## 5.3 | Deep dive: the double slit | tank | Two gaps, three rubber ducks, and light that can add up to darkness.
- Young's light, early 1800s | | double-slit/index.html
. X | Double-slit experiment | Two narrow openings, one strange pattern, and more than 200 years of arguments.
- The stripe lab | | double-slit/lab.html
. Q | Coherence | Waves that keep the same rhythm long enough to make steady stripes. Two separate lamps don't.
- Stripes, talked through | | double-slit/math.html
. L | Double-slit equation | Stripes spread out with longer waves, a farther screen, or slits that sit closer together. | spacing = λ L / d
- One at a time, 1909 to 2013 | | double-slit/one-at-a-time.html
. I | Wave–particle duality | It travels like a wave and lands like a dot.
. X | Single-electron interference | Electrons sent one by one still build up stripes. Filmed in Italy in the 1970s and in Japan in 1989.
. X | Controlled double slit | In 2013, a sliding shutter opened and closed the two slits while electrons went through one at a time.
- Which slit was it? | | double-slit/which-slit.html
. I | Which-path information | Any lasting record of the route erases the stripes. A person looking isn't required.
. I | Complementarity | The clearer the path, the fainter the stripes.
. X | Einstein's floating slits | Single atoms stood in for the slits in 2025. The more an atom gave away the path, the weaker the stripes.
. X | Quantum eraser | Erase the path record and the stripes can be recovered, once you sort the hits.
. X | Delayed-choice experiment | Choose what to measure after the particle has passed the slits. It still doesn't change the past.
- So what went through? | o | double-slit/what-went-through.html
. X | Molecule interference | Clumps of thousands of atoms still make quantum stripes.
. X | Slits in time | In 2023, a film that flashed open twice made stripes in light's color instead of its direction.
## 5.4 | Entanglement | dice | Two coins that always agree, a bet you can't win, a phone that can't ring, and a cat behind one of 16 doors.
- Two particles, one state | | quantum/entanglement.html
. E | Entanglement | Two particles can share one state, so their results match up in ways no pre-arranged plan can copy.
- Einstein's objection | | quantum/einsteins-objection.html
. I | EPR paradox | Einstein and two colleagues argued in 1935 that quantum theory must be missing something.
- Bell's test | | quantum/bells-test.html
. L | Bell's theorem | A way to test whether the answers were fixed in advance by local causes. They weren't.
- Why it can't send messages | | quantum/no-messages.html
. L | No-communication theorem | Each side sees only random results until the two lists are compared.
. L | No-cloning theorem | An unknown quantum state can't be copied.
. E | Quantum teleportation | Moving a state, not an object, and only with the help of an ordinary message.
- Quantum computers | | quantum/quantum-computers.html
. I | Qubit | A bit that can be a blend of 0 and 1 until it's read.
## 5.5 | What does it mean? | branches | A hundred years on, nobody agrees. Hear four answers, and see how 1,100 physicists voted.
- The measurement problem | o | quantum/measurement.html
. I | Measurement problem | The theory says states blend smoothly, yet every measurement gives one answer.
. T | Copenhagen interpretation | Use the rules, get the odds, and be careful about asking what's "really" going on.
- Many worlds | u | quantum/many-worlds.html
. T | Many-worlds interpretation | Every outcome happens, each in its own branch.
- Pilot waves | u | quantum/pilot-waves.html
. T | Pilot-wave theory | Particles always have positions and are steered by a wave.
- Collapse theories | u | quantum/collapse.html
. T | Objective collapse | Large quantum blends collapse by themselves. Unlike the others, this can be tested.

# 6 | matter | Matter | crystal | #9a5528 | Why solids are solid, water is wet, magnets stick, and chips can think.
## 6.1 | Solids | crystal | Why your hand doesn't sink through the table, and why a paper clip bends but a plate shatters.
- Why solid things are solid |  | matter/index.html
. I | Stability of matter | Twice the stuff takes up twice the room. Proved in 1967, and it only works because electrons won't share a state.
. I | Van der Waals force | A weak pull between neutral things, from electron clouds sloshing in step. Geckos walk on it.
. I | States of matter | Solid, liquid, and gas are the same atoms with different amounts of shaking.
- Crystals |  | matter/crystals.html
. L | Bragg's law | X-rays bounce off layers of atoms and add up only at certain angles, which gives away how the layers are spaced. | n λ = 2 d sin θ
. L | Kepler conjecture | Nothing packs round things tighter than a greengrocer's pile: 74% full. Guessed in 1611, proved in 1998. | π/√18 ≈ 0.74
. O | Quasicrystal | Perfectly ordered atoms in a pattern that never repeats. Said to be impossible until 1982.
- Why metal bends and glass breaks |  | matter/metal-and-glass.html
. I | Dislocation | A wrinkle in a crystal. Metal bends when wrinkles move, one row of atoms at a time.
. L | Griffith's crack law | Four times the crack, half the strength. | σ = √(2Eγ / πa)
. X | Prince Rupert's drop | A glass tadpole that survives a hammer on the head and explodes if you nick its tail.
## 6.2 | Liquids and flow | boat | Why steel ships float, how wings throw air, and why nobody can fully predict a faucet.
- Pressure and floating |  | matter/floating.html
. L | Archimedes' principle | Water pushes up exactly as hard as the weight of the water you moved aside. | push up = weight of water moved
. L | Pascal's principle | Push on trapped fluid anywhere and the push shows up everywhere. Car brakes run on it.
. E | Périer on the mountain | In 1648 a tube of mercury dropped three inches on the way up a mountain. Air has weight.
. X | The Magdeburg hemispheres | Thirty horses couldn't pull apart two bowls with no air inside.
- Lift, drag, and flight |  | matter/flight.html
. I | Lift | A wing throws air down, and the air throws the wing up.
. I | Drag | The push of the air against you. Twice the speed, four times the drag.
. I | Stall | Tilt a wing too far and the air on top lets go.
. I | Terminal velocity | The speed where drag matches your weight and you stop speeding up.
. L | Bernoulli's principle | Where a smooth flow runs faster, its pressure is lower. | p + ½ρv² = constant
- Turbulence |  | matter/turbulence.html
. I | Reynolds number | One number that says if a flow will be smooth or wild. | Re = ρvL / μ
. E | Reynolds's dye experiment | A thread of dye in a glass pipe, smooth one moment and tangled the next. Manchester, 1883.
. L | Navier–Stokes equations | Newton's laws for flowing stuff, with stickiness. There's a million-dollar question about them. | ρ(∂v/∂t + v·∇v) = −∇p + μ∇²v
. I | Vortex street | The parade of swirls behind a post, spinning left, right, left, right.
. I | Kolmogorov's cascade | Big swirls feed smaller ones until stickiness turns the last ones to heat.
## 6.3 | Magnets and superconductors | levitate | What a fridge magnet is up to, and the strange things that happen when it gets cold enough.
- Why some things are magnetic |  | matter/magnets.html
. I | Domain | A patch of iron whose atoms all point the same way.
. C | Curie temperature | Where heat beats agreement and a magnet lets go. | iron: 1,418°F
. I | Diamagnetism | Water pushes back, very gently, against any magnet. It's how you float a frog.
. X | The floating frog | 1997, sixteen teslas, one unbothered frog.
- Superconductors |  | matter/superconductors.html
. E | Onnes and the mercury | April 8, 1911. The resistance dropped to nothing, and they looked for a short circuit.
. I | Cooper pair | Two electrons that travel together, helped by a dent in the crystal.
. I | Meissner effect | A superconductor pushes magnetic fields out. It's why the magnet floats.
. I | BCS theory | Bardeen, Cooper, and Schrieffer's 1957 explanation: electrons pair up and move as one.
. Q | How do the ceramics do it? | Found in 1986. Still no agreed answer.
- Superfluids and other odd states |  | matter/superfluids.html
. I | Superfluid | Helium below 2.17 degrees flows without friction, and climbs out of its cup.
. I | Bose–Einstein condensate | A gas so cold that thousands of atoms act as one. First made in 1995.
. I | Quantum vortex | A whirlpool that only comes in one size.
. I | Time crystal | A pattern that repeats in time.
. I | Supersolid | A crystal that flows through itself.
## 6.4 | Chips and lasers | chip | Sand that does arithmetic, and light that marches in step.
- Conductors, insulators, and the ones in between |  | matter/conductors.html
. I | Energy bands | In a solid, the energies electrons can have spread into bands with gaps between them. The gap decides who conducts.
. L | Ohm's law | Push twice as hard and twice the current flows. | V = I R
. I | Semiconductor | A material with a small gap. Heat, light, or a pinch of the right atoms lets it conduct.
. I | Doping | Adding a few foreign atoms per million to supply extra electrons, or missing ones called holes.
- The transistor |  | matter/transistor.html
. I | Transistor | A switch with no moving parts, worked by electricity. Bell Labs, 1947.
. I | Logic gate | A few switches wired to answer a yes-or-no question.
. I | Moore's law | The number of transistors on a chip doubled about every two years. A trend, not a law of nature.
- Lasers and LEDs |  | matter/lasers.html
. I | Stimulated emission | Light passing a charged-up atom makes it add an exact copy. Einstein, 1917.
. O | Laser | Light of one color, all in step. Theodore Maiman's ruby was first, in 1960.
. O | LED | Electrons and holes meet at a border and give off light. The size of the gap sets the color.
. I | Population inversion | More atoms charged up than not, which a laser needs.

# 7 | forces | Forces and particles | quarks | #3f7a26 | What everything is made of, and the four ways it interacts.
## 7.1 | Inside the atom | traps | Run a reactor by hand, try to pull a quark loose, and squeeze everyone alive into a sugar cube.
- The nucleus |  | forces/index.html
. X | Rutherford's gold foil | A few particles bounced straight back, so atoms must have a tiny hard center.
. P | Proton and neutron | The nucleus is built from these, and each contains three main quarks.
- The strong force |  | forces/strong-force.html
. I | Strong force | Holds quarks together and nuclei along with them. It's the strongest of the four.
. E | Color confinement | Pull two quarks apart and the energy makes new ones. You never see one alone.
- Radioactivity and the weak force |  | forces/radioactivity.html
. L | Radioactive decay law | No one can say when one atom will decay, but half of any large batch goes in a fixed time. | N = N₀ e^{−λt}
. I | Weak force | Changes one kind of quark into another. It helps the Sun burn.
. I | Alpha, beta, and gamma | Three kinds of radiation: stopped by paper, by thin metal, or by thick lead.
- Fission and fusion |  | forces/fission-fusion.html
. I | Binding energy | A nucleus weighs less than its parts. The missing mass is the energy that holds it together. | E = Δm c²
. I | Chain reaction | One split releases neutrons that split more.
## 7.2 | Quantum fields | neon | Hit a field until a particle falls out, drop some antimatter, and weigh a cup of nothing.
- Particles as ripples |  | forces/quantum-fields.html
. T | Quantum field theory | Every electron is a ripple in the same electron field, so they're all identical.
. T | Quantum electrodynamics | Light and electrons, tested to about ten decimal places or better.
- Antimatter |  | forces/antimatter.html
. Q | Dirac equation | It joined quantum theory to special relativity and predicted antimatter.
. P | Positron | The electron's opposite, found in 1932. PET scans use it.
- Feynman diagrams | b | forces/feynman-diagrams.html
. I | Feynman diagram | A stick-figure sketch that stands for a precise calculation.
- Virtual particles, and what they aren't |  | forces/virtual-particles.html
. I | Virtual particles | Handy pieces of a calculation. They aren't tiny balls popping in and out.
. E | Casimir effect | Two metal plates very close together get pushed toward each other in a vacuum.
## 7.3 | The Standard Model | candies | All of matter on one shelf, a sombrero that gives you weight, and ghosts that walk through a light-year of lead.
- Quarks and leptons |  | forces/standard-model.html
. T | Standard Model | Every known particle and three of the four forces in one theory. Gravity isn't included.
. P | Quarks | Six kinds: up, down, charm, strange, top, bottom.
. P | Leptons | Electrons, their two heavier cousins the muon and tau, and three neutrinos.
. P | Force carriers | Photons, gluons, and the W and Z.
- Symmetry as a rulebook | b | forces/rulebook.html
. I | Gauge symmetry | Demand that certain relabelings change nothing, and the forces have to exist.
- The Higgs |  | forces/higgs.html
. P | Higgs boson | A ripple in the field that gives many particles their mass. Found at CERN in 2012.
- Neutrinos that change type |  | forces/neutrinos.html
. E | Neutrino oscillation | They switch identity in flight, so they must have mass.
## 7.4 | What it leaves out | fridge | A fridge magnet beats a planet, every particle gets a twin with a silly name, and nobody can explain why you exist.
- Why is there more matter than antimatter? | o | forces/more-matter.html
. I | Matter–antimatter asymmetry | The Big Bang should have made equal amounts, which would have wiped each other out.
- Why is gravity so weak? | o | forces/why-gravity-is-weak.html
. I | Hierarchy problem | A fridge magnet beats the pull of the whole Earth. Nobody knows why.
- Supersymmetry | u | forces/supersymmetry.html
. T | Supersymmetry | A hidden partner for every particle. The Large Hadron Collider hasn't found any.
- One force to unify them | u | forces/unification.html
. T | Grand unified theories | The forces might merge at extreme energies. The proton decay they predict hasn't been seen.

# 8 | universe | The universe | galaxy | #26346f | Where it all came from, and the 95% of it we can't identify.
## 8.1 | Expansion | egg | Everything is running away from everything, two pigeons take the blame, and the Big Bang happened where you're sitting.
- Measuring cosmic distance | b | cosmos/index.html
. I | Cosmic distance ladder | Each measuring method calibrates the next, from nearby stars out to distant galaxies.
. I | Parallax | Nearby stars seem to shift as Earth goes around the Sun, which gives their distance.
. O | Cepheid variables | Pulsing stars whose rhythm reveals their true brightness. Henrietta Leavitt found the pattern.
- Everything is moving apart |  | cosmos/expansion.html
. L | Hubble–Lemaître law | The farther away a galaxy is, the faster it's receding. | v = H₀ d
. E | Cosmological redshift | Light stretches along with the space it crosses.
. Q | Friedmann equation | How the expansion rate depends on what the universe contains.
- The steady state universe | x | cosmos/steady-state.html
. T | Steady state theory | A universe with no beginning, topped up with new matter. The oldest light ruled it out.
- The Big Bang |  | cosmos/big-bang.html
. T | Big Bang | The universe was once hot, dense, and everywhere. It wasn't an explosion into empty space.
. I | Age of the universe | About 13.8 billion years.
- The oldest light |  | cosmos/oldest-light.html
. O | Cosmic microwave background | The afterglow from when the universe first turned transparent, about 380,000 years in.
## 8.2 | Stars | beacon | How a heap of gas holds itself up, who cooked the atoms in your arm, and a quarter-inch of scruff that turned out to be a dead star.
- How stars shine |  | cosmos/stars.html
. I | Nuclear fusion in stars | Hydrogen squeezes into helium, and a little mass becomes light.
. I | Hertzsprung–Russell diagram | Plot stars by color and brightness, and their life stories appear.
- Where the elements came from |  | cosmos/elements.html
. I | Nucleosynthesis | Hydrogen came from the Big Bang. The calcium in your bones came from stars.
. O | Supernova | A star's explosion, which can briefly outshine its whole galaxy.
- Neutron stars |  | cosmos/neutron-stars.html
. O | Neutron star | More than the Sun's mass in a ball the size of a city.
. O | Pulsar | A spinning neutron star that sweeps a beam past us like a lighthouse.
. L | Chandrasekhar limit | A white dwarf heavier than about 1.4 Suns can't hold itself up.
## 8.3 | The dark universe | pie | Drag something invisible across the sky, wait a year at the bottom of a mine, and question the suspects over the number nobody can agree on.
- Galaxies spin too fast |  | cosmos/fast-galaxies.html
. E | Galaxy rotation curves | Outer stars orbit so fast that they should fly off. Vera Rubin's measurements made this hard to ignore.
- Dark matter | o | cosmos/dark-matter.html
. I | Dark matter | Something with gravity and no light, about five times as common as ordinary matter.
. X | Bullet Cluster | Two galaxy clusters collided, and most of the gravity ended up away from most of the visible matter.
- Modified gravity | u | cosmos/modified-gravity.html
. T | MOND | Change the law of gravity instead of adding dark matter. It does well for single galaxies and poorly for clusters.
- The expansion is speeding up |  | cosmos/speeding-up.html
. X | Supernova surveys of 1998 | Distant supernovae looked too dim, so the expansion must be accelerating.
- Dark energy | o | cosmos/dark-energy.html
. I | Dark energy | Whatever is driving the acceleration. It's about 70% of the universe's energy.
. C | Cosmological constant, Λ | The simplest version: empty space has a little energy of its own.
- Is dark energy changing? | o | cosmos/changing.html
. I | Evolving dark energy | Recent galaxy surveys hint that it may be weakening. The evidence isn't settled.
- Two answers for the expansion rate | o | cosmos/hubble-tension.html
. I | Hubble tension | Two careful methods disagree about how fast the universe is expanding.
## 8.4 | Beginning and end | candle | Blow space up faster than light, pick how the universe dies, and jump between bubbles until you find one with people in it.
- Inflation | u | cosmos/inflation.html
. T | Cosmic inflation | A tiny instant of enormous growth. It explains a lot, but direct proof is missing.
- How might it end? | o | cosmos/the-end.html
. I | Heat death, Big Rip, Big Crunch | Fading out, tearing apart, or falling back in. Fading out fits the current evidence best.
- The multiverse | u | cosmos/multiverse.html
. I | Multiverse | Other universes beyond ours. It's unclear whether this could ever be tested.

# 9 | everyday | Everyday world | storm | #0b7fa6 | Weather, planets, bodies, gadgets, and games: the same laws, out in the open.
## 9.1 | Sky and weather | storm | Where the wind comes from, what a thundercloud is charging, and how a rainbow finds you.
- Rainbows and halos |  | everyday/index.html
. E | Rainbow | Light piles up at 42 degrees from the point opposite the Sun. Everyone sees their own.
. E | Alexander's band | The darker strip of sky between a double rainbow's two bows.
. E | Halo and sun dogs | Ice crystals bend light by at least 22 degrees, making a ring or two bright spots by the Sun.
- Wind and storms |  | everyday/wind.html
. I | Coriolis effect | On a turning planet, moving things drift sideways. It steers storms and ignores sinks. | a = 2 Ω v sin(latitude)
. E | Sea breeze | Land heats faster than water, so wind blows in by day and out by night.
. E | Hurricane | A heat engine that runs on warm seawater.
- Lightning |  | everyday/lightning.html
. E | Lightning | Air holds charge back until it breaks down, and then it's a wire.
. X | Franklin's kite, 1752 | It proved clouds are electric. It wasn't struck.
. Q | How lightning starts | The fields measured in clouds look too weak. Not settled.
- Climate and the greenhouse effect |  | everyday/climate.html
. E | Greenhouse effect | Some gases catch heat leaving the ground and send part of it back. Without it, Earth would average 0°F.
. I | Climate sensitivity | How much warmer it gets when carbon dioxide doubles: about 5°F, probably between 4.5 and 7.
. X | Foote's experiment, 1856 | Jars of gas in the sun. The carbon dioxide one got hottest.
## 9.2 | Earth and planets | core | A hot core, a drifting crust, and a disk of dust that turned into real estate.
- Inside the Earth |  | everyday/inside-earth.html
. O | Inner core | A ball of solid iron the size of Pluto, as hot as the surface of the Sun. The squeeze keeps it solid.
. I | Plate tectonics | The Earth's shell is in pieces that slide about as fast as your fingernails grow.
. I | Shadow zone | The part of the world that an earthquake's waves can't reach. It's how we found the core.
- Earthquakes |  | everyday/earthquakes.html
. I | Elastic rebound | Rock bends for a century, then snaps back in a minute.
. Q | Moment magnitude | How big a quake is, from how much rock moved and how far. | one step up = 32 times the energy
. I | P and S waves | The fast push arrives first, the slow shake second. The gap tells you how far away it was.
- How planets form |  | everyday/planets.html
. I | Snow line | The distance from a star where water freezes. Giants form past it.
. I | Giant impact | Something the size of Mars hit the young Earth, and the Moon is made of what flew off.
. I | Meter barrier | Boulders break when they collide, so nobody's sure how planets get past that size.
## 9.3 | Life and the body | ant | Why ants can fall off a skyscraper, and how you see, hear, and stay warm.
- Why size matters |  | everyday/size.html
. L | Square-cube law | Double the length of something and it has four times the surface and eight times the weight. | 2 × longer = 4 × surface = 8 × weight
. L | Kleiber's law | Big animals burn less per pound. Nobody agrees on exactly why. | energy ≈ weight to the ¾ power
. I | Surface tension | Water has a skin. You don't notice, but to a bug it's flypaper.
- How you see and hear |  | everyday/senses.html
. I | Three-color vision | Every color you see is three numbers. That's how a screen fakes yellow.
. X | Finding your blind spot | Cover an eye, stare at a cross, and make a cat vanish.
. O | Cochlea | The ear's rolled-up keyboard, where each spot answers to one note.
- The body as an engine |  | everyday/body.html
. Q | Basal metabolic rate | The power it takes just to be alive: about 85 watts.
. I | Evaporative cooling | Sweat only cools you if it dries.
. O | ATP synthase | A spinning motor in your cells that recharges your fuel.
## 9.4 | Machines and gadgets | oven | What's going on inside the things you own, from the microwave to the map on your phone.
- The microwave oven |  | everyday/microwave.html
. O | Magnetron | The radar tube in your oven that makes the microwaves.
. I | Dielectric heating | Waves twist water molecules back and forth, and the jostling is heat.
. O | Faraday cage | A metal box, or a mesh with small holes, that waves can't get through.
- GPS |  | everyday/gps.html
. I | Finding a position from clocks | A time difference is a distance. Four satellites give you where and when.
. E | Relativity in GPS | The satellites' clocks gain 38 millionths of a second a day.
. X | Tracking Sputnik, 1957 | Two physicists found its orbit from the way its beep changed pitch.
- The power grid |  | everyday/grid.html
. I | High-voltage transmission | Push hard and send a trickle, and the wire stays cool. | loss = current² × resistance
. I | Grid frequency | All the generators turn together, 60 times a second. If they slow down, someone's short.
. E | Cascading blackout | One line drops out, its load jumps to the next, and that one goes too.
. I | Duck curve | What solar panels do to dinnertime.
- Seeing inside you: X-rays and MRI |  | everyday/xray.html
. X | Röntgen's X-rays, 1895 | A screen lit up across a dark room, and then he saw his own bones.
. I | CT scan | Shadows from every side, and enough arithmetic to turn them into a slice.
. E | Magnetic resonance | Hydrogen in a magnet answers to one radio note. That's an MRI.
## 9.5 | Music and sport | guitar | Why a violin isn't a flute, and why a curveball curves.
- Musical instruments |  | everyday/instruments.html
. I | Overtones | The faint higher notes riding on top of every note. Their mix is why a violin isn't a flute. | f, 2f, 3f, 4f …
. E | A clarinet's closed end | Close one end of a tube and its lowest note drops an octave. | f = v/4L
. E | Beats | Two nearly equal pitches throb together, once for every wave they differ by. | f₁ − f₂
. I | Equal temperament | Twelve equal steps to the octave, so every key is a little wrong and none is unbearable. | 2^(1/12) ≈ 1.0595
. Q | Can you hear a Stradivarius? | Blind tests keep saying no.
- Curveballs and golf dimples |  | everyday/curveballs.html
. E | Magnus effect | A spinning ball throws air to one side, and gets pushed to the other.
. E | Dimples | Rough up a golf ball and it flies twice as far, because stirred-up air clings around the back.
. E | Knuckleball | Take away the spin, and the stitches push the ball wherever they like.
- Bicycles |  | everyday/bicycles.html
. I | Why bicycles stay up | A rolling bike steers into its own falls. Gyroscopes are only a small part of it.
. E | Countersteering | To turn right, you first steer left. Everybody does it, and almost nobody knows. | tan(lean) = v²/gr
. I | Gears | Trade a hard push for more turns. The work stays the same.
. E | Air drag | Go twice as fast and the air takes eight times the power. | P ∝ v³

# 10 | edge | The edge | strings | #b83a62 | Where the theories run out and the good arguments start.
## 10.1 | Where the theories collide | gears | Zoom past everything anyone has ever seen, throw your tea in a black hole, and try to unburn a book.
- Why gravity and quantum clash | o | edge/index.html
. I | Quantum gravity | Our two best theories give nonsense when combined at the smallest scales.
. I | Problem of time | Quantum theory uses an outside clock. General relativity says there isn't one.
- The smallest meaningful length | u | edge/smallest-length.html
. C | Planck length | The scale where both theories should matter at once. | ≈ 1.6 × 10⁻³⁵ m
- Hawking radiation | u | edge/hawking-radiation.html
. E | Hawking radiation | Black holes should glow faintly and slowly evaporate. It hasn't been seen from a real one.
. Q | Black hole entropy | A black hole's entropy grows with its surface area, not its volume. | S = k c³ A / 4Għ
- Do black holes destroy information? | o | edge/information.html
. I | Black hole information paradox | Quantum theory says information survives. Hawking's calculation says it doesn't.
## 10.2 | Candidate theories | mail | Zoom in until space turns to chain mail, find a hidden dimension on a garden hose, and read the universe off a soup can.
- String theory | u | edge/strings.html
. T | String theory | Every particle is a tiny vibrating string, in a universe with extra dimensions.
- Loop quantum gravity | u | edge/loop-gravity.html
. T | Loop quantum gravity | Space itself comes in tiny indivisible pieces. It has no decisive test so far.
- Emergent gravity | u | edge/emergent-gravity.html
. T | Emergent gravity | Gravity might not be fundamental, much as temperature is a summary of moving atoms.
- The universe as a hologram | u | edge/hologram.html
. I | Holographic principle | Everything inside a region might be described by information on its boundary.
. T | AdS/CFT correspondence | A worked example of holography, in a universe that isn't shaped like ours.
## 10.3 | How science decides | hammer | Shoot at a barn, find out why two chemists should have been dead, and screw in the cable that nearly sank Einstein.
- How a theory gets tested | b | edge/testing.html
. I | Falsifiability | A useful theory says what would prove it wrong.
. I | Five sigma | The usual bar for claiming a particle discovery: about a 1 in 3.5 million fluke.
- Cold fusion | x | edge/cold-fusion.html
. X | Cold fusion claim | Announced in 1989 and never reliably repeated.
- The neutrinos that seemed to beat light | x | edge/fast-neutrinos.html
. X | OPERA neutrino anomaly | In 2011 neutrinos appeared to beat light. A loose fiber-optic cable was a big part of it.
## 10.4 | New findings | logbook | A corkboard of everything new since late 2024, how solid each one is, and six bets for you to seal.
- A running log of results that changed a page |  | edge/new-findings.html
`;
/* ---------- parser ---------- */
(function () {
  const KIND = { L: "Law", I: "Idea", E: "Effect", X: "Experiment", Q: "Equation", O: "Object", P: "Particle", C: "Constant", T: "Theory" };
  const TAG = { b: "Building block", o: "Open question", u: "Untested", x: "Ruled out" };
  const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const parts = []; let part, ch, pg;
  for (const line of DIRECTORY_TEXT.split("\n")) {
    const m = line.match(/^(##|#|-|\.) (.*)$/); if (!m) continue;
    // "|ψ|²" lives inside a formula, so only split on spaced bars
    const f = m[2].split(/ \|(?= |$)/).map(s => s.trim());
    if (m[1] === "#") parts.push(part = { n: f[0], id: f[1], title: f[2], img: f[3], color: f[4], pitch: f[5], ch: [] });
    else if (m[1] === "##") part.ch.push(ch = { n: f[0], title: f[1], img: f[2] || "", text: f[3] || "", part, pages: [] });
    else if (m[1] === "-") ch.pages.push(pg = { title: f[0], tag: (f[1] || "")[0] || "", url: f[2] || "", ch, part, items: [] });
    else pg.items.push({ kind: f[0], kindName: KIND[f[0]], name: f[1], text: f[2], formula: f[3] || "", page: pg, ch, part, id: slug(f[1]) });
  }
  window.SITE = { parts, KIND, TAG, slug, chapters: parts.flatMap(p => p.ch), pages: parts.flatMap(p => p.ch.flatMap(c => c.pages)) };
  SITE.items = SITE.pages.flatMap(p => p.items);
})();
