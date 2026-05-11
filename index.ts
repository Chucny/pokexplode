import "frida-il2cpp-bridge";

Il2Cpp.perform(function(){
    const AssemblyCSharp = Il2Cpp.domain.assembly("Assembly-CSharp").image;

    const EncounterInteractionState  = 
		AssemblyCSharp.class(
			"Niantic.Holoholo.Encounter.EncounterInteractionState"
		);

    const AttemptCapture = EncounterInteractionState.method("AttemptCapture");
    const ThrowStruct = AttemptCapture.parameters[0].type.class
    const ThrowStructFields = ThrowStruct.fields;

    // @ts-expect-error
    AttemptCapture.implementation = function(
    this: Il2Cpp.Object, obj: Il2Cpp.Object) {
        obj.field(ThrowStructFields[2].name).value = 0.00;      //Killzone Size
        obj.field(ThrowStructFields[3].name).value = true;      //Curveball
        obj.field(ThrowStructFields[4].name).value = true;      //Hit killzone 

        if(!obj.field(ThrowStructFields[5].name).value){
            return this.method<Il2Cpp.Object>("AttemptCapture").invoke(obj);
        }
        
        //Recover missed ball (By not returning: Error: expected a pointer)
    }  
});