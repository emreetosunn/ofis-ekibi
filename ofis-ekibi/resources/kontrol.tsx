import React from 'react';
import {AbsoluteFill, Composition, registerRoot, useCurrentFrame} from 'remotion';

function TestScene() {
  const frame = useCurrentFrame();
  return <AbsoluteFill style={{backgroundColor: '#12283a', color: '#fff',
    justifyContent: 'center', paddingLeft: 32, fontFamily: 'Arial', fontSize: 32}}>
    Ofis Ekibi
    <div style={{position:'absolute', top:160, left:32 + frame * 7,
      height:12, width:48, backgroundColor:'#ffbc55'}} />
  </AbsoluteFill>;
}
function Root() {
  return <Composition id="OfisKontrol" component={TestScene}
    durationInFrames={24} fps={24} width={320} height={240} />;
}
registerRoot(Root);
