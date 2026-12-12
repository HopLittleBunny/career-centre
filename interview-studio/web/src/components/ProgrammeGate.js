import React from 'react';

export default function ProgrammeGate({loading,children}) {
  if(!loading)return children;
  return React.createElement('section',{className:'programme-loading',role:'status','aria-live':'polite'},
    React.createElement('h2',null,'Loading your interview programme'),
    React.createElement('p',null,'Preparing your role, evidence and questions…')
  );
}
