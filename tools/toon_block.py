# ---- TOON / cel shading (clean look like the references): flat colors, 2 tones, no light noise
TOON = "--toon" in sys.argv
if TOON:
    LDIR = Vector((-0.35, -0.55, 0.76)).normalized()
    for m in list(bpy.data.materials):
        if not m.use_nodes or "Principled BSDF" not in m.node_tree.nodes:
            continue
        nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        bc = b.inputs["Base Color"]
        src = bc.links[0].from_socket if bc.is_linked else None
        col = tuple(bc.default_value)
        estr = b.inputs["Emission Strength"].default_value
        out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
        em = nt.nodes.new("ShaderNodeEmission")
        if estr > 0:
            em.inputs["Strength"].default_value = max(1.0, estr * 0.5)
            if src: nt.links.new(src, em.inputs["Color"])
            else: em.inputs["Color"].default_value = col
        else:
            geo = nt.nodes.new("ShaderNodeNewGeometry")
            dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
            dot.inputs[1].default_value = LDIR
            nt.links.new(geo.outputs["Normal"], dot.inputs[0])
            ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
            cr.interpolation = "CONSTANT"
            cr.elements[0].position = 0.0; cr.elements[0].color = (0.62, 0.62, 0.66, 1)
            cr.elements[1].position = 0.32; cr.elements[1].color = (1, 1, 1, 1)
            madd = nt.nodes.new("ShaderNodeMath"); madd.operation = "MULTIPLY_ADD"
            madd.inputs[1].default_value = 0.5; madd.inputs[2].default_value = 0.5
            nt.links.new(dot.outputs["Value"], madd.inputs[0])
            nt.links.new(madd.outputs[0], ramp.inputs["Fac"])
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
            mix.inputs["Factor"].default_value = 1.0
            if src: nt.links.new(src, mix.inputs[6])
            else: mix.inputs[6].default_value = col
            nt.links.new(ramp.outputs["Color"], mix.inputs[7])
            nt.links.new(mix.outputs[2], em.inputs["Color"])
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    S.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0
