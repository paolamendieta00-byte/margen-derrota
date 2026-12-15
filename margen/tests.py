from otree.api import Bot, Submission, SubmissionMustFail, expect
from . import *
import random


def call_live_method(method, page_class=None, group=None, **kwargs):
    """Simula a cada participante resolviendo sumas con una habilidad al azar.
    Llama directamente a la función en vivo de la página (compatible con oTree 5 y 6)."""
    live = page_class.live_method
    for player in group.get_players():
        res = live(player, {'tipo': 'inicio'})
        habilidad = random.randint(3, 14)
        for _ in range(habilidad + 3):
            problema = res[player.id_in_group]['problema']
            correcta = sum(int(x) for x in problema.split(' + '))
            valor = correcta if random.random() < habilidad / (habilidad + 3) else correcta + 1
            res = live(player, {'tipo': 'respuesta', 'valor': valor})


class PlayerBot(Bot):
    def play_round(self):
        yield SubmissionMustFail(Bienvenida, dict(consentimiento=False, sexo='Mujer'))
        yield Bienvenida, dict(consentimiento=True, sexo=random.choice(['Mujer', 'Hombre']))
        yield InstruccionesGenerales
        yield SubmissionMustFail(InstruccionesR1, dict(comp_r1=1))
        yield InstruccionesR1, dict(comp_r1=2)
        yield Submission(TareaR1, {}, timeout_happened=True, check_html=False)
        yield EleccionInicial, dict(eleccion_inicial=random.choice(['pieza', 'comparar']), comp_inicial=3)
        yield Loteria, dict(loteria=random.randint(1, 6))
        yield InstruccionesTorneo, dict(comp_torneo=1)
        yield Submission(TareaTorneo, {}, timeout_happened=True, check_html=False)

        p = self.player
        expect(p.tratamiento, 'in', [0, 1])
        expect(p.margen, p.rival_torneo - p.s2)
        if p.tratamiento == 1:
            expect('Su rival resolvió', 'in', self.html)
        else:
            expect('Su rival resolvió', 'not in', self.html)
        yield Resultado

        yield EleccionR3, dict(eleccion_r3=random.choice(['pieza', 'torneo']))
        yield Creencias, dict(creencia=random.randint(1, 4), atrib_habilidad=3, atrib_suerte=2)
        yield Submission(TareaR3, {}, timeout_happened=True, check_html=False)
        yield Cuestionario, dict(edad=21, carrera='Economía', semestre=5,
                                 margen_recordado='perdi', margen_recordado_num=2)
        expect(self.player.payoff, '>=', 0)
        expect("Total", "in", self.html)
