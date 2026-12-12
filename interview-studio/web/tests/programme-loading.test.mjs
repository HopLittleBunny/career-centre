import test from 'node:test';
import assert from 'node:assert/strict';
import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import ProgrammeGate from '../src/components/ProgrammeGate.js';
import {shouldLoadDefaultProgramme} from '../src/lib/session.mjs';

function starterActions(){return React.createElement('button',null,'Start preparing the sample');}

test('the initial configured-programme render gates starter actions before the fetch effect begins',()=>{
  let starterMounted=false;
  function Starter(){starterMounted=true;return starterActions();}
  const loading=shouldLoadDefaultProgramme({path:'/programmes/current.json',hasSavedSession:false});
  const html=renderToStaticMarkup(React.createElement(ProgrammeGate,{loading},React.createElement(Starter)));
  assert.match(html,/Loading your interview programme/);
  assert.doesNotMatch(html,/Start preparing the sample/);
  assert.equal(starterMounted,false,'The starter view must not mount or expose actions during programme loading.');
});

test('after loading settles either the supplied programme or the usable failure fallback can render',()=>{
  const loaded=renderToStaticMarkup(React.createElement(ProgrammeGate,{loading:false},React.createElement('button',null,'Start tailored preparation')));
  const failed=renderToStaticMarkup(React.createElement(ProgrammeGate,{loading:false},starterActions()));
  assert.match(loaded,/Start tailored preparation/);
  assert.match(failed,/Start preparing the sample/);
  assert.doesNotMatch(failed,/Loading your interview programme/);
});

test('saved sessions and unconfigured builds remain immediately usable without a loading gate',()=>{
  for(const options of [{path:'/programmes/current.json',hasSavedSession:true},{path:'',hasSavedSession:false}]){
    const html=renderToStaticMarkup(React.createElement(ProgrammeGate,{loading:shouldLoadDefaultProgramme(options)},starterActions()));
    assert.match(html,/Start preparing the sample/);
  }
});
